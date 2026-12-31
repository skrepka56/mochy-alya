# Alya FM

![Alya FM • Red Ribbon and Golden Hour • player layout preview](Alya-FM.png)

Two unofficial themes for **Mochy Music on Android**, inspired by *Alya Sometimes Hides Her Feelings in Russian*. Each ZIP includes a full player, mini player, navigation bar, Home and Library.

## Choose one theme · 4.0.1

| Theme | What changes | Download |
| --- | --- | --- |
| **Red Ribbon** | Alya on ivory, a red bow on the seek bar, and dedicated Lyrics and Queue buttons | [Red Ribbon ZIP](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/RedRibbon-4.0.1.mochyymodule.zip) |
| **Golden Hour** | Masha in a sunset classroom, plum controls and a live lyric preview when synced lyrics are available | [Golden Hour ZIP](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/GoldenHour-4.0.1.mochyymodule.zip) |

## Install

1. Download one ZIP above. Keep it zipped. GitHub’s **Code → Download ZIP** contains the repository and cannot be imported as a module.
2. Open **Settings → Module Manager** in Mochy. Disable the previous Alya FM or any other active player theme.
3. Choose **Add modules → Add from a file**, select the ZIP and enable it.
4. Play a song and tap the mini player to expand it. You can turn Home and Library off individually in the module settings.

**Upgrading from 4.0.0?** The two themes now have separate IDs. Import your choice manually. To switch later, disable one before enabling the other. The unversioned module ZIP in this repository is Red Ribbon.

## What changed

Some phones showed only the artwork in 4.0.0. Track details, the seek bar and playback buttons now live in the main player layout. Home uses a single portrait and a Now Playing card. The old split banner and empty pinned section are gone.

The image above is a layout preview with sample track data. Actual Android spacing and fonts may vary. The [older HTML demo](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/mochy-alya.html) and players.png illustrate the original 4.0.0 concept. They use sample content and do not show the current Android layout.

If anything looks off, [open an issue](https://github.com/skrepka56/mochy-alya/issues/new) with your theme, Mochy version, phone model and a screenshot with private details hidden.

## Build and verification

Run `python3 build.py` from a fresh checkout. The script extracts the 4.0.0 base from mochy-alya-source.zip, builds both themes and checks the archive contents and player blocks in portrait, landscape and tablet layouts. ZIP timestamps may differ between builds. [SHA256SUMS](SHA256SUMS) applies to the published files. Device coverage is limited.

Fan project by **skrepka56**. Character rights belong to their respective owners. The illustrations and demo audio were generated with AI. The module ZIPs contain no audio or executable scripts. DM Sans is distributed with its SIL Open Font License in fonts/OFL.txt.
