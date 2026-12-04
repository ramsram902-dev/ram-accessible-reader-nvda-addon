# -*- coding: utf-8 -*-
# Ram Accessible Reader — NVDA global plugin.
#
# Brings Ram Accessible Reader, a free reading app built for blind and
# low-vision readers, one keystroke away from anywhere in Windows:
#
#   * NVDA+Shift+R  Open Ram Accessible Reader in the default browser.
#   * NVDA+Shift+H  Hear the latest headlines: the top stories from the
#     Reader's own news service are fetched and shown in a browseable
#     message that can be read with the screen reader, without opening
#     a browser.
#
# A "Ram Accessible Reader" item is also added to the NVDA Tools menu.
#
# Copyright (C) 2026 Ramar D
# This program is free software, distributed under the terms of the
# GNU General Public License, version 2.

import json
import threading
import urllib.request
import webbrowser

import addonHandler
import globalPluginHandler
import ui
import wx
from scriptHandler import script

addonHandler.initTranslation()

READER_URL = "https://ram-accessible-reader-ramsram902-4060.vercel.app/"
NEWS_API_URL = READER_URL + "api/news?view=latest&lang=en"
USER_AGENT = "RamAccessibleReader-NVDA-Addon/1.0"


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	"""Open Ram Accessible Reader, and hear its latest headlines, from anywhere."""

	scriptCategory = _("Ram Accessible Reader")

	def __init__(self):
		super().__init__()
		self._menuItem = None
		try:
			import gui
			toolsMenu = gui.mainFrame.sysTrayIcon.toolsMenu
			self._menuItem = toolsMenu.Append(
				wx.ID_ANY,
				_("&Ram Accessible Reader"),
				_("Open Ram Accessible Reader in the default browser"),
			)
			gui.mainFrame.sysTrayIcon.Bind(wx.EVT_MENU, self._onMenu, self._menuItem)
		except Exception:
			# The menu is a convenience only; the scripts below are the
			# add-on's real surface and must keep working without it.
			self._menuItem = None

	def terminate(self):
		try:
			if self._menuItem is not None:
				import gui
				gui.mainFrame.sysTrayIcon.toolsMenu.Remove(self._menuItem)
				self._menuItem = None
		except Exception:
			pass
		super().terminate()

	def _onMenu(self, event):
		self._openReader()

	def _openReader(self):
		ui.message(_("Opening Ram Accessible Reader"))
		webbrowser.open(READER_URL)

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
		thread = threading.Thread(target=self._fetchHeadlines, daemon=True)
		thread.start()

	def _fetchHeadlines(self):
		try:
			request = urllib.request.Request(
				NEWS_API_URL, headers={"User-Agent": USER_AGENT}
			)
			with urllib.request.urlopen(request, timeout=20) as response:
				data = json.loads(response.read().decode("utf-8"))
			items = data.get("items") or []
			lines = []
			for item in items[:10]:
				title = (item.get("title") or "").strip()
				if not title:
					continue
				paper = (item.get("paper") or "").strip()
				lines.append("%s: %s" % (paper, title) if paper else title)
			if not lines:
				raise ValueError("no headlines in response")
			text = "\n".join(lines)
			title = _("Ram Accessible Reader - latest headlines")
			wx.CallAfter(ui.browseableMessage, text, title=title)
		except Exception:
			wx.CallAfter(
				ui.message,
				_("Could not fetch the headlines. Please check the internet connection."),
			)
