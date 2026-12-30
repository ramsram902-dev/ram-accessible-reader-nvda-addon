# -*- coding: utf-8 -*-
# Ram Accessible Reader — NVDA global plugin.
#
# Brings Ram Accessible Reader, a free reading app for everyone, and visually
# impaired people can also use it fully, one keystroke away from anywhere in Windows.
# Every section of the Reader has its own shortcut, and the news
# sections can also be read inside NVDA without opening a browser:
#
#   NVDA+Shift+R  Reader home          NVDA+Shift+H  Latest headlines
#   NVDA+Shift+N  News by category     NVDA+Shift+C  Current affairs
#   NVDA+Shift+1  NCERT Books          NVDA+Shift+2  State Board Books
#   NVDA+Shift+3  News                 NVDA+Shift+4  Government Orders
#   NVDA+Shift+5  Current Affairs      NVDA+Shift+A  Ram AI
#   NVDA+Shift+D  Document Reader      NVDA+Shift+E  Editorial
#   NVDA+Shift+F  Search               NVDA+Shift+G  GK
#   NVDA+Shift+I  History              NVDA+Shift+J  Government Acts
#   NVDA+Shift+K  Knowledge Explorer   NVDA+Shift+L  Tamil Literature
#   NVDA+Shift+S  Study Together      NVDA+Shift+O  Indian Constitution
#   NVDA+Shift+P  Practice Tests       NVDA+Shift+Q  Thirukkural
#   NVDA+Shift+T  Tables               NVDA+Shift+B  Document Scanner    
#   NVDA+Shift+V  Religion Books       NVDA+Shift+W  Exam Notifications
#   NVDA+Shift+X  Competitive Exams    NVDA+Shift+Y  Favorites
#   NVDA+Shift+Z  Reading Calculator
#
# Section shortcuts open the Reader in the browser at that section.
# All gestures can be changed in NVDA's Input Gestures dialog, under
# the "Ram Accessible Reader" category. The NVDA Tools menu also has a
# "Ram Accessible Reader" submenu listing every section, and the
# add-on has its own page in NVDA Settings (language for headlines and
# current affairs, and how many headlines to show).
#
# Copyright (C) 2026 Ramar D
# This program is free software, distributed under the terms of the
# GNU General Public License, version 2.

import json
import threading
import urllib.request
import webbrowser

import addonHandler
import config
import globalPluginHandler
import gui
import ui
import wx
from gui import guiHelper
from gui.settingsDialogs import NVDASettingsDialog, SettingsPanel
from scriptHandler import script

addonHandler.initTranslation()

READER_URL = "https://ram-accessible-reader-ramsram902-4060.vercel.app/"
USER_AGENT = "RamAccessibleReader-NVDA-Addon/1.3"
CA_ORDER = ["tamilnadu", "india", "world", "technology"]

# The Reader's 24 news categories: (id, English label, Tamil label).
CATEGORIES = [
	("technology", "Technology", "தொழில்நுட்பம்"),
	("sports", "Sports", "விளையாட்டு"),
	("business", "Business", "வணிகம்"),
	("cinema", "Cinema", "சினிமா"),
	("crime", "Crime", "குற்றம்"),
	("education", "Education", "கல்வி"),
	("jobs", "Jobs", "வேலைவாய்ப்பு"),
	("health", "Health", "ஆரோக்கியம்"),
	("science", "Science", "அறிவியல்"),
	("agriculture", "Agriculture", "விவசாயம்"),
	("politics", "Politics", "அரசியல்"),
	("environment", "Environment", "சுற்றுச்சூழல்"),
	("devotion", "Devotion", "பக்தி"),
	("law", "Law & Justice", "சட்டம் & நீதி"),
	("lifestyle", "Lifestyle", "வாழ்க்கை முறை"),
	("travel", "Travel & Tourism", "பயணம் & சுற்றுலா"),
	("literature", "Literature & Books", "இலக்கியம் & புத்தகங்கள்"),
	("women", "Women", "பெண்கள்"),
	("disability", "Disability", "மாற்றுத்திறனாளிகள்"),
	("weather", "Weather News", "வானிலை செய்திகள்"),
	("history", "History", "வரலாறு"),
	("space", "Space", "விண்வெளி"),
	("auto", "Automobiles", "ஆட்டோமொபைல்"),
	("realestate", "Real Estate", "ரியல் எஸ்டேட்"),
]

# Every Reader section that a shortcut or menu item opens in the
# browser: (feature id, label, gesture or None). The web app opens the
# section directly when its address ends with #open=<feature id>.
SECTIONS = [
	("ncert", "NCERT Books", "kb:NVDA+shift+1"),
	("state", "State Board Books", "kb:NVDA+shift+2"),
	("news", "News", "kb:NVDA+shift+3"),
	("go", "Government Orders", "kb:NVDA+shift+4"),
	("ca", "Current Affairs", "kb:NVDA+shift+5"),
	("ramai", "Ram AI", "kb:NVDA+shift+a"),
	("dr", "Document Reader", "kb:NVDA+shift+d"),
	("editorial", "E-News", "kb:NVDA+shift+e"),
	("search", "Search", "kb:NVDA+shift+f"),
	("gk", "GK", "kb:NVDA+shift+g"),
	("history", "History", "kb:NVDA+shift+i"),
	("govt", "Government Acts", "kb:NVDA+shift+j"),
	("knowledge", "Knowledge Explorer", "kb:NVDA+shift+k"),
	("tamilit", "Tamil Literature", "kb:NVDA+shift+l"),
	("studytogether", "Study Together", "kb:NVDA+shift+s"),
	("const", "Indian Constitution", "kb:NVDA+shift+o"),
	("practice", "Practice Tests", "kb:NVDA+shift+p"),
	("kural", "Thirukkural", "kb:NVDA+shift+q"),
	("tables", "Tables", "kb:NVDA+shift+t"),
	("docscanner", "Document Scanner", "kb:NVDA+shift+b"),
	("religion", "Religion Books", "kb:NVDA+shift+v"),
	("examnotify", "Exam Notifications", "kb:NVDA+shift+w"),
	("exams", "Competitive Exams", "kb:NVDA+shift+x"),
	("favorites", "Favorites", "kb:NVDA+shift+y"),
	("calculator", "Reading Calculator", "kb:NVDA+shift+z"),
]

config.conf.spec["ramAccessibleReader"] = {
	"language": "string(default='en')",
	"headlineCount": "integer(default=10)",
}


def _lang():
	try:
		return config.conf["ramAccessibleReader"]["language"]
	except Exception:
		return "en"


def _count():
	try:
		return int(config.conf["ramAccessibleReader"]["headlineCount"])
	except Exception:
		return 10


def _fetchJson(url):
	request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
	with urllib.request.urlopen(request, timeout=20) as response:
		return json.loads(response.read().decode("utf-8"))


def _headlineLines(items, limit):
	lines = []
	for item in items[:limit]:
		title = (item.get("title") or "").strip()
		if not title:
			continue
		paper = (item.get("paper") or "").strip()
		lines.append("%s: %s" % (paper, title) if paper else title)
	return lines


class RamReaderSettingsPanel(SettingsPanel):
	"""The add-on's page in NVDA Settings."""

	title = _("Ram Accessible Reader")

	def makeSettings(self, settingsSizer):
		helper = guiHelper.BoxSizerHelper(self, sizer=settingsSizer)
		self._langChoice = helper.addLabeledControl(
			_("Language for headlines and current affairs"),
			wx.Choice,
			choices=[_("English"), _("Tamil")],
		)
		self._langChoice.SetSelection(1 if _lang() == "ta" else 0)
		self._countChoice = helper.addLabeledControl(
			_("Number of headlines to show"),
			wx.Choice,
			choices=["5", "10", "15", "20"],
		)
		counts = [5, 10, 15, 20]
		self._countChoice.SetSelection(
			counts.index(_count()) if _count() in counts else 1
		)

	def onSave(self):
		config.conf["ramAccessibleReader"]["language"] = (
			"ta" if self._langChoice.GetSelection() == 1 else "en"
		)
		config.conf["ramAccessibleReader"]["headlineCount"] = [5, 10, 15, 20][
			self._countChoice.GetSelection()
		]


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	"""Open every Ram Accessible Reader section, and hear its news, anywhere."""

	scriptCategory = _("Ram Accessible Reader")

	def __init__(self):
		super().__init__()
		self._menu = None
		try:
			NVDASettingsDialog.categoryClasses.append(RamReaderSettingsPanel)
		except Exception:
			pass
		try:
			toolsMenu = gui.mainFrame.sysTrayIcon.toolsMenu
			submenu = wx.Menu()
			homeItem = submenu.Append(
				wx.ID_ANY, _("&Home"), _("Open Ram Accessible Reader")
			)
			gui.mainFrame.sysTrayIcon.Bind(
				wx.EVT_MENU, lambda event: self._openReader(), homeItem
			)
			submenu.AppendSeparator()
			for featureId, label, _gesture in SECTIONS:
				item = submenu.Append(
					wx.ID_ANY,
					label,
					_("Open %s in Ram Accessible Reader") % label,
				)
				gui.mainFrame.sysTrayIcon.Bind(
					wx.EVT_MENU,
					lambda event, f=featureId, l=label: self._openSection(f, l),
					item,
				)
			self._menu = toolsMenu.AppendSubMenu(
				submenu,
				_("&Ram Accessible Reader"),
				_("Open a Ram Accessible Reader section"),
			)
		except Exception:
			# The menu is a convenience only; the scripts below are the
			# add-on's real surface and must keep working without it.
			self._menu = None

	def terminate(self):
		try:
			NVDASettingsDialog.categoryClasses.remove(RamReaderSettingsPanel)
		except Exception:
			pass
		try:
			if self._menu is not None:
				gui.mainFrame.sysTrayIcon.toolsMenu.Remove(self._menu)
				self._menu = None
		except Exception:
			pass
		super().terminate()

	def _openReader(self):
		ui.message(_("Opening Ram Accessible Reader"))
		webbrowser.open(READER_URL)

	def _openSection(self, featureId, label):
		ui.message(_("Opening %s") % label)
		webbrowser.open(READER_URL + "#open=" + featureId)

	def _fetchFailed(self):
		wx.CallAfter(
			ui.message,
			_("Could not fetch. Please check the internet connection."),
		)

	@script(
		description=_("Open Ram Accessible Reader in the default browser"),
		gesture="kb:NVDA+shift+r",
	)
	def script_openReader(self, gesture):
		self._openReader()

	@script(
		description=_("Hear the latest headlines from Ram Accessible Reader"),
		gesture="kb:NVDA+shift+h",
	)
	def script_headlines(self, gesture):
		ui.message(_("Fetching the latest headlines"))
		threading.Thread(target=self._fetchHeadlines, daemon=True).start()

	def _fetchHeadlines(self):
		try:
			data = _fetchJson(READER_URL + "api/news?view=latest&lang=" + _lang())
			lines = _headlineLines(data.get("items") or [], _count())
			if not lines:
				raise ValueError("no headlines in response")
			wx.CallAfter(
				ui.browseableMessage,
				"\n".join(lines),
				title=_("Ram Accessible Reader - latest headlines"),
			)
		except Exception:
			self._fetchFailed()

	@script(
		description=_("Choose a news category and hear its top headlines"),
		gesture="kb:NVDA+shift+n",
	)
	def script_newsByCategory(self, gesture):
		lang = _lang()
		labels = [ta if lang == "ta" else en for _id, en, ta in CATEGORIES]
		dialog = wx.SingleChoiceDialog(
			gui.mainFrame,
			_("Choose a news category"),
			_("Ram Accessible Reader - news by category"),
			labels,
		)
		try:
			if dialog.ShowModal() != wx.ID_OK:
				return
			catId = CATEGORIES[dialog.GetSelection()][0]
			label = labels[dialog.GetSelection()]
		finally:
			dialog.Destroy()
		ui.message(_("Fetching %s headlines") % label)
		threading.Thread(
			target=self._fetchCategory, args=(catId, label), daemon=True
		).start()

	def _fetchCategory(self, catId, label):
		try:
			data = _fetchJson(
				READER_URL + "api/news?cat=%s&lang=%s" % (catId, _lang())
			)
			lines = _headlineLines(data.get("items") or [], _count())
			if not lines:
				wx.CallAfter(
					ui.browseableMessage,
					_("No headlines right now in %s.") % label,
					title=_("Ram Accessible Reader - %s") % label,
				)
				return
			wx.CallAfter(
				ui.browseableMessage,
				"\n".join(lines),
				title=_("Ram Accessible Reader - %s") % label,
			)
		except Exception:
			self._fetchFailed()

	@script(
		description=_("Hear today's current affairs as plain information"),
		gesture="kb:NVDA+shift+c",
	)
	def script_currentAffairs(self, gesture):
		ui.message(_("Fetching today's current affairs"))
		threading.Thread(target=self._fetchCurrentAffairs, daemon=True).start()

	def _fetchCurrentAffairs(self):
		try:
			data = _fetchJson(READER_URL + "api/current-affairs?lang=" + _lang())
			categories = data.get("categories") or {}
			lines = []
			for key in CA_ORDER:
				group = categories.get(key) or {}
				items = group.get("items") or []
				if not items:
					continue
				lines.append("== %s ==" % (group.get("label") or key))
				for item in items[:5]:
					title = (item.get("title") or "").strip()
					if not title:
						continue
					desc = (item.get("description") or "").strip()
					if desc:
						lines.append("%s - %s" % (title, desc[:240]))
					else:
						lines.append(title)
				lines.append("")
			if not lines:
				raise ValueError("no current affairs in response")
			wx.CallAfter(
				ui.browseableMessage,
				"\n".join(lines).strip(),
				title=_("Ram Accessible Reader - current affairs"),
			)
		except Exception:
			self._fetchFailed()


def _makeSectionScript(featureId, label, gesture):
	def sectionScript(self, gesture_):
		self._openSection(featureId, label)

	return script(
		description=_("Open %s in Ram Accessible Reader") % label,
		gesture=gesture,
	)(sectionScript)


for _featureId, _label, _gesture in SECTIONS:
	setattr(
		GlobalPlugin,
		"script_open_" + _featureId,
		_makeSectionScript(_featureId, _label, _gesture),
	)
