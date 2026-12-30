# Alya After Hours

A fan-made **Mochy Music** theme inspired by *Alya Sometimes Hides Her Feelings in Russian*.

![Illustrated preview of Last Train, Blue Hour and Piano Duet](players.png)

[Download the Android module](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/mochy-alya.mochyymodule.zip) · [Download the offline HTML demo](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/mochy-alya.html) · [Source kit](https://github.com/skrepka56/mochy-alya/raw/refs/heads/main/mochy-alya-source.zip)

## Choose a scene

| Style | Setting |
| --- | --- |
| **Last Train** | A full-screen portrait of Alya at a snowy platform |
| **Blue Hour** | Headphones in an empty classroom at dusk |
| **Piano Duet** | Alya and Masachika sharing earphones at sunset |

Each player has its own lyrics and queue views with shared controls. The theme also includes a lock screen player, navigation bar, mini player, dark surfaces, DM Sans, a classroom-night palette and a frosted station background on Home, Search and Library.

## Install on Android

1. Save **mochy-alya.mochyymodule.zip** without extracting it.
2. In Mochy Music, open **Settings → Module Manager → Add modules → Add from a file**.
3. Select the ZIP and enable **Alya After Hours**. Move it above other looks if their colors or navigation bar take priority.
4. Long-press the expanded player to pick a style. Use **Customize** to choose Rose, Ice, Lilac or Apricot, adjust snowfall, and toggle the visualizer, round artwork, current line or volume bar.
5. Optionally select **Alya • Last Train** in Mochy's lock screen player settings.

Disable the module to restore the previous look. Installing a newer ZIP with the same ID updates this theme in place. The module contains local artwork, fonts and a JSON manifest. No JavaScript, external requests or audio files run inside Mochy.

## Try it offline

Save **mochy-alya.html** and open it in a modern browser. Press Play, open the queue, tap a sample lyric to seek, or add audio files from your device. The three short instrumentals and sample lines are original demo material. The HTML simulates the player screens. Android uses Mochy's own playback, queue, audio lab and lyrics. The banner is an illustrative layout preview.

## Build and verify

Extract **mochy-alya-source.zip** and run the following inside the extracted directory.

```sh
python3 build.py
node test.cjs
```

Edit build.py to change the generated manifest. The build uses the Python standard library. The optional poster generator requires Sharp. The archive checks cover file integrity, local asset references and block counts. The demo smoke tests use stand-in DOM elements. On-device Android testing is pending. Please include your app version, phone model, player style and screenshot in layout reports.

## Credits

By skrepka56. Unofficial fan project. Character rights belong to their respective owners. Artwork and instrumental clips were generated with AI for this project. DM Sans is bundled under the SIL Open Font License in module/fonts/OFL.txt.

[Mochy Music module guide](https://mochy.fun/wiki/#modules-player)
