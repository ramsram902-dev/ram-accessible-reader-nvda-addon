# Ram Accessible Reader — NVDA add-on

An NVDA add-on that brings [Ram Accessible Reader](https://ram-accessible-reader-ramsram902-4060.vercel.app/), a free reading app for everyone, and visually impaired people can also use it fully, one keystroke away from anywhere in Windows.

## Commands

Every section of the Reader has its own shortcut. Section shortcuts open the Reader in the browser at that section; the headline, category and current affairs shortcuts read inside NVDA without a browser. Every gesture can be reassigned in NVDA's Input Gestures dialog, under the "Ram Accessible Reader" category. The NVDA Tools menu also has a "Ram Accessible Reader" submenu listing every section.

| Shortcut | Opens |
| --- | --- |
| `NVDA+Shift+R` | Reader home |
| `NVDA+Shift+H` | Latest headlines, read inside NVDA |
| `NVDA+Shift+N` | News by category, read inside NVDA |
| `NVDA+Shift+C` | Current affairs, read inside NVDA |
| `NVDA+Shift+1` | NCERT Books |
| `NVDA+Shift+2` | State Board Books |
| `NVDA+Shift+3` | News |
| `NVDA+Shift+4` | Government Orders |
| `NVDA+Shift+5` | Current Affairs section |
| `NVDA+Shift+A` | Ram AI |
| `NVDA+Shift+D` | Document Reader |
| `NVDA+Shift+E` | E-News |
| `NVDA+Shift+F` | Search |
| `NVDA+Shift+G` | GK |
| `NVDA+Shift+I` | History |
| `NVDA+Shift+J` | Government Acts |
| `NVDA+Shift+K` | Knowledge Explorer |
| `NVDA+Shift+L` | Tamil Literature |
| `NVDA+Shift+S` | Study Together |
| `NVDA+Shift+O` | Indian Constitution |
| `NVDA+Shift+P` | Practice Tests |
| `NVDA+Shift+Q` | Thirukkural |
| `NVDA+Shift+T` | Tables |
| `NVDA+Shift+B` | Document Scanner |
| `NVDA+Shift+V` | Religion Books |
| `NVDA+Shift+W` | Exam Notifications |
| `NVDA+Shift+X` | Competitive Exams |
| `NVDA+Shift+Y` | Favorites |
| `NVDA+Shift+Z` | Reading Calculator |

## Settings

In NVDA Settings, the "Ram Accessible Reader" page lets you choose the language for headlines and current affairs (English or Tamil) and how many headlines are shown (5, 10, 15 or 20).

## What is in the Reader

- School and college textbooks (NCERT and Tamil Nadu State Board) and 2,686 books
- Public exam papers with answers
- Daily news from many newspapers — the newspaper's name is announced before every headline — plus editorials and current affairs in plain information form
- General knowledge lessons, the Indian Constitution and the Bible in 22 languages
- A built-in read-aloud player; every list is names-only and fully operable with a screen reader
- Ram AI answers the questions users ask, searching the net for answers

## Get Ram Accessible Reader everywhere

- Web app: https://ram-accessible-reader-ramsram902-4060.vercel.app/
- Android app on APKPure: https://apkpure.com/ram-accessible-reader/com.ramaccessiblereader.app
- Windows desktop app: https://drive.google.com/uc?id=1gcF_d04owAASbmpssSi5jfVe3fXhp98s&export=download
- Product Hunt: https://www.producthunt.com/products/ram-accessible-reader?launch=ram-accessible-reader
- Hugging Face: https://huggingface.co/spaces/ramsram902/ram-accessible-reader
- Android app on PhonePe App Store: https://www.phonepeappstore.com/apps/books-and-reference/ram-accessible-reader/com.ramaccessiblereader.app?page=details&id=com.ramaccessiblereader.app

## Download the add-on

https://ram-accessible-reader-ramsram902-4060.vercel.app/ramAccessibleReader-1.3.0.nvda-addon

## Building

The installable package is a plain zip of the `addon/` folder, renamed to `.nvda-addon`:

```sh
cd addon
zip -r ../ramAccessibleReader-1.3.0.nvda-addon manifest.ini globalPlugins doc
```

## Author and license

Ramar D, Computer Instructor, Karna Vidya Foundation — ramsram902@gmail.com

Licensed under the GNU General Public License, version 2: https://www.gnu.org/licenses/old-licenses/gpl-2.0.txt
