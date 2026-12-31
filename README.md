# Alya FM

Two illustrated players for Mochy Music, inspired by *Alya Sometimes Hides Her Feelings in Russian*.

![Design preview of Red Ribbon with Alya and Golden Hour with Masha](players.png)

[Android module](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/mochy-alya.mochyymodule.zip) · [Interactive HTML demo](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/mochy-alya.html) · [Source kit](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/mochy-alya-source.zip)

## Choose a player

**Red Ribbon** pairs Alya’s silver hair and red ribbon with bold type on ivory. The bow follows playback. Tap Lyrics or Queue below the controls to switch pages.

**Golden Hour** places Masha in a sunset classroom. A translucent plum panel holds the album art and controls. When synced lyrics are available, tap the lyric area to open the full view. The space stays clear when lyrics are unavailable.

## Install or update

1. Download **mochy-alya.mochyymodule.zip** and keep it zipped.
2. Open **Settings → Module Manager → Add modules → Add from a file** in Mochy. Enable **Alya FM**. Existing GitHub installs can check for updates instead.
3. Long-press the expanded player and select **Red Ribbon** or **Golden Hour**. The old player styles have been retired. The module ID is unchanged.
4. In the Alya FM settings, turn the custom Home and Library screens on or off individually.

## Preview

Open the downloaded HTML in a modern browser. On mobile use the selector above the player. Both views share one playback session. Tap Play to start a short original demo, use the queue or add a local audio file. The HTML uses sample artwork and lyrics. Local audio stays on your device. The Android ZIP contains no demo music or scripts.

The preview image is a design render. The native player uses real track metadata, cover art, playback position and lyrics. Its spacing, fonts, blur and cropping can vary by device and Mochy version. Landscape and tablet layouts use a compact split view. Android device testing is still pending.

## Build

Extract **mochy-alya-source.zip**. Run `python3 build.py` to build and validate the Android archive. The source kit includes the base app settings and all assets. To rebuild the previews with Node and Sharp installed, run `node poster.cjs`, then `node test.cjs` for logic checks. The optional `icons.cjs` script renders the transport icons.

Unofficial fan project by skrepka56. Character rights belong to their owners. Portraits, sample artwork and demo instrumentals were made with AI. DM Sans is bundled under the SIL Open Font License. See module/fonts/OFL.txt.
