# Ram Accessible Reader — NVDA add-on

An NVDA add-on that brings [Ram Accessible Reader](https://ram-accessible-reader-ramsram902-4060.vercel.app/), a free reading app built for blind and low-vision readers, one keystroke away from anywhere in Windows.

## Commands

| Gesture | Action |
| --- | --- |
| `NVDA+Shift+R` | Open Ram Accessible Reader in the default browser |
| `NVDA+Shift+H` | Hear the latest headlines: the top stories from the Reader's own news service, shown in a browseable message — no browser needed |

Both gestures can be reassigned in NVDA's Input Gestures dialog, under the “Ram Accessible Reader” category. The open command is also on the NVDA Tools menu.

## What is in the Reader

- School and college textbooks (NCERT and Tamil Nadu State Board) and over 2,300 library books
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

## Download the add-on

https://ram-accessible-reader-ramsram902-4060.vercel.app/ramAccessibleReader-1.0.0.nvda-addon

## Building

The installable package is a plain zip of the `addon/` folder, renamed to `.nvda-addon`:

```sh
cd addon
zip -r ../ramAccessibleReader-1.0.0.nvda-addon manifest.ini globalPlugins doc
```

## Author and license

Ramar D, Computer Instructor, Karna Vidya Foundation — ramsram902@gmail.com

Licensed under the GNU General Public License, version 2: https://www.gnu.org/licenses/old-licenses/gpl-2.0.txt
