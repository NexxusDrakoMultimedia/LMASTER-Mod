<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Nexxus Drako Multimedia -->

# LMASTER Tools {version}

Three Windows programs for *Let's Make a Soccer Team!*. You don't need
Python, and you don't need these to play the LMASTER Mod: the mod's own
download has the patches.

| Program | What it does |
|---|---|
| `editor.exe` | the mod editor: change players, clubs, kits, text and more, and build your own disc or patch. Its Randomizer tab makes a randomized disc from a run string |
| `saveeditor.exe` | the save editor: change a career on a PCSX2 memory card |
| `randomizer.exe` | the randomizer for a terminal. It also runs every other tool of the project |

## Before you start

Keep the folders of this download together, as they are. A build looks
for `LMASTER-Mod` and `LMAST-Realism` beside `LMAST-Tools`.

You need your own disc image, the Redump dump of either release
([README](https://github.com/NexxusDrakoMultimedia/LMASTER-Mod#what-you-need)).
No game data is in this download. You need about 7 GB of free space for
the game's files, and about 4 GB for each disc you build.

1. Unzip the download to a folder of your own, such as `C:\Games`. Not
   `Program Files`: the programs write beside themselves.
2. Open the `LMAST-Tools` folder and double-click `editor.exe` or
   `saveeditor.exe`.
3. The first time, a window asks for your disc image. Choose the
   original European `.iso`, not a compressed or patched one, and press
   **Copy the files**. It takes a few minutes, and then the editor opens.
   You only do this once.

To edit the Japanese release, do that first, then right-click an empty
spot in the folder, choose **Open in Terminal**, and run this to add the
Japanese disc:

```text
.\randomizer.exe --tool discsetup.py open
```

Windows may warn that it doesn't know the programs, because they aren't
signed. Check the download against the `.sha256` file on the release page
first. If they match, choose **More info**, then **Run anyway**.

Back up your memory card before you edit a save.

## The guide

What every tab and page does is in the project's
[USAGE.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/{commit}/USAGE.md).
Where it says `python SRC/<tool>.py`, type
`.\randomizer.exe --tool <tool>.py`.

## Licence and source

The programs are free software under the GNU General Public License,
version 3 or later (`LMAST-Tools/LICENSE`). Their source is
[LMAST-Reverse at commit {commit}](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/tree/{commit}),
and `SRC/makeexe.py` there packs them. The licences of Python and the
libraries inside are in `LMAST-Tools/licenses`. The logos in
`LMASTER-Mod/logos` are all rights reserved, and the font's licence is
beside it.
