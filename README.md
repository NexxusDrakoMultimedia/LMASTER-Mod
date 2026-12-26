<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Nexxus Drako Multimedia -->

# LMASTER Mod

**A fan-made fix-and-restore mod for *Let's Make a Soccer Team!* on
PlayStation 2 (European and Japanese releases).**

LMASTER fixes bugs the game shipped with, in the 3D match too, and
brings back features that were switched off. The Classic edition adds the real names and grounds
of the 2005-06 season. Full and Max add those and a hidden third tier
below each second division, and Max also makes the economy and injuries
more of a challenge. The full list is in [CHANGELOG.md](CHANGELOG.md). How each
change works, with what's been tested, is in LMAST-Reverse's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/DOC/LMASTER_MOD.md).

> **Version 0.12.0.** Some changes still need more testing in real games
> (they're marked in the changelog). Keep a copy of your original disc
> image and your memory card, and please tell us what you find (see
> [Reporting a problem](#reporting-a-problem)).
>
> **Your saves aren't guaranteed to work in this version.** Don't load a
> save you care about without backing up your memory card first, and
> until 1.0.0 don't get too attached to an LMASTER career: a later
> version may not load it. See [Your saves](#your-saves).

---

## Which edition do I want?

| | **Lite** | **Classic** | **Full** | **Max** |
|---|---|---|---|---|
| Bug fixes and restored features | ✅ | ✅ | ✅ | ✅ |
| Match fixes: players go to the ball beside them, stay onside, and use both wings and the right gaps | ✅ | ✅ | ✅ | ✅ |
| Restored "two months" and "nine months" injury lines | ✅ | ✅ | ✅ | ✅ |
| The game speaks of you, the club owner, as they/them | ✅ | ✅ | ✅ | ✅ |
| A third tier, shown in the Information menu, and the game ends after one season last in the second division | | | ✅ | ✅ |
| Six scenes cut from the original game play again | | ✅ | ✅ | ✅ |
| Better matches for both teams: passing, shooting, headers, defending and pressing, and no result decided in advance | | | ✅ | ✅ |
| Referees who differ, from very lenient to very strict | | | ✅ | ✅ |
| A new club starts at the bottom of the world ranking, and promoted clubs hold on better | | | ✅ | ✅ |
| Fairer league fixtures, and national cups that finish before the season ends | | | ✅ | ✅ |
| Real names of leagues, competitions, clubs, nations and grounds (2005-06) | | ✅ | ✅ | ✅ |
| Grounds of their real size, with more varied sponsor boards | | ✅ | ✅ | ✅ |
| LMAST Realism's crests, badges, match pictures and league logos on the disc | | ✅ | ✅ | ✅ |
| A sponsor and kit maker on every club's shirt, bigger sponsors for bigger clubs | | ✅ | ✅ | ✅ |
| Club and sponsor eras: computer clubs change manager, tactics and kits, and sponsors their rating, every few seasons | | ✅ | ✅ | ✅ |
| A Team Stats page and each player's popularity: numbers the game keeps hidden | | ✅ | ✅ | ✅ |
| Make your own player in the game's player editor at the start of a year, or bring one in from *Virtua Pro Football* ([legends](LEGENDS.md)) | | ✅ | ✅ | ✅ |
| An EU passport for every player you make, so he never takes a non-EU place | | ✅ | ✅ | |
| The game's text, badges and shirt numbers in a modern font (Roboto Condensed), and money up to 12 digits | | ✅ | ✅ | ✅ |
| A title-screen banner with the mod's version and edition | ✅ | ✅ | ✅ | ✅ |
| New intro screens, and the mod's own credits after an ending | ✅ | ✅ | ✅ | ✅ |
| An Easter egg: two extra sponsors | | | ✅ | ✅ |
| The best real players raised to the level of the game's made-up greats (European disc) | | | | ✅ |
| Harder economy (dearer facilities, smaller late-game income) | | | | ✅ |
| Balance changes (injuries, transfers, reputation, fans, merchandise, PR, camps, tours) | | | | ✅ |
| Your world ranking and your reputation together decide your sponsors, scouts, the Transfer List, salaries and crowds; players grow to their full potential | | | | ✅ |
| Saves | Your existing saves; they load on the original disc and back | Your existing saves; they load on the original disc and back | Its own saves; new career | Its own saves; new career |

- **Pick Lite** if you want the game as it was meant to be, with the
  bugs fixed, and you want to carry on with your current careers.
- **Pick Classic** for the real clubs, names and grounds with the game
  as it was otherwise: no third tier, the original economy, and saves
  that load on the original disc and back, so your current careers
  carry on too.
- **Pick Full** for a deeper league system and the real clubs and
  grounds without a harder economy: the third tier and its harsher
  relegation, and matches that play better for both teams.
- **Pick Max** for the hard edition, made to punish mistakes: everything
  in Full, plus a harder economy and balance changes. Money is tight,
  reputation is slow to earn and quick to lose, and a bad season can
  drag the next one down with it. For the original economy with the
  fixes and new content, pick Full.

Full and Max keep their saves apart from the original game and from each
other, so nothing gets mixed up. Lite and Classic use the original
game's saves. You can have all four: patch a copy of the disc for each.

Classic is new in 0.8.0. From 0.8.0 on, Lite and Classic hold only
changes that keep your saves as the original game has them, so a
career moves between them and the original disc either way.

## What you need

1. **Your own copy of the game** as a disc image (`.iso`): the European
   release, *Let's Make a Soccer Team!*, SLES-54151, or the Japanese
   release (see [The Japanese release](#the-japanese-release)). This mod
   contains no game files. You must make the disc image from a game you
   own.
2. **The PCSX2 emulator** ([pcsx2.net](https://pcsx2.net)). The mod is
   made and tested on PCSX2 (see [Real PS2s](#real-ps2s)).
3. **A patching program** for `.xdelta` files:
   - Windows: **Delta Patcher** (recommended) or **xdelta UI**.
   - Mac or Linux: **xdelta3** (in most package managers, for example
     `brew install xdelta` or `sudo apt install xdelta3`).
4. **This mod's files**: `LMASTER-Mod-0.12.0.zip` from the
   [Releases page](https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/releases).
   Unzip it anywhere.

## Step 1: Check your disc image

The patch only works on one exact disc image, the one listed by
[Redump](https://redump.info/disc/12334/). Your `.iso` must be
**3,548,184,576 bytes**, and its fingerprint must match one of these:

| Fingerprint | Value |
|---|---|
| CRC-32 | `1c34e97e` |
| MD5 | `adadf32f4fd418b60632813b011c3388` |
| SHA-1 | `78771805294c924b68fe4aa01ad52f70229abb9d` |

How to check on Windows: right-click an empty spot in the folder that
holds your `.iso`, choose **Open in Terminal**, and type
`Get-FileHash -Algorithm MD5 *.iso`. Or use any hashing program (if you
have 7-Zip, right-click the file and choose **CRC SHA**). These values
are also in `HASHES.txt`. The Japanese release's values are in [The
Japanese release](#the-japanese-release).

**Is your image a `.cso`, `.zso` or `.chd`?** Those are compressed and
can't be patched. Turn it back into an `.iso` first (for a CHD: `chdman
extractdvd`; for a CSO: **maxcso** with `--decompress`), check it as
above, then patch. You can compress the patched image again afterwards.

## Step 2: Patch it

**Make a copy of your original `.iso` first, and keep it.** You'll need
it for future versions of the mod.

**With Delta Patcher (Windows):**

1. Open Delta Patcher.
2. **Original file:** choose your `.iso`.
3. **XDelta patch:** choose `LMASTER-Mod-0.12.0-Lite.xdelta`,
   `LMASTER-Mod-0.12.0-Classic.xdelta`, `LMASTER-Mod-0.12.0-Full.xdelta`
   or `LMASTER-Mod-0.12.0-Max.xdelta`. For the Japanese release, choose
   the file of the same edition in the `Japan` folder.
4. Click the cog icon and **untick "Backup original file"** if you
   already made a copy (it saves several GB). Click **Apply patch**.
5. Wait. The disc is big, so this can take a minute or two. Delta
   Patcher overwrites the file you chose with the patched game, so
   rename it to something like `LMASTER Full.iso`.

**With xdelta3 (Mac, Linux or Windows command line):**

```bash
xdelta3 -d -s "original.iso" "LMASTER-Mod-0.12.0-Full.xdelta" "LMASTER Full.iso"
```

**"The file you are trying to patch is not the right one"** means your
disc image doesn't match (Step 1). It may be compressed, a different
region, or a bad dump.

You can check the patched image against the values in `HASHES.txt`, but
if the patcher finished without an error, it's right.

## Step 3: Play

Open the patched `.iso` in PCSX2 just like the original. That's it.

### Real PS2s

The patched disc image is a normal PS2 disc image, so in principle it
should also work on a modded PlayStation 2 that can play disc images or
burned discs. Testing and supporting real hardware is beyond the scope
of this release, though: if you try it, you're on your own, but we'd
love to hear how it went. The widescreen patches are for PCSX2 only.

### Your saves

**No save is guaranteed to work.** The mod is still in testing (until
1.0.0), so any version may change what a save holds. Before you load a
save you care about on a patched disc, back up your memory card (copy
the card file from PCSX2's `memcards` folder). Don't get too attached to
an LMASTER career before 1.0.0: a later version may need a new one.

- **Lite** uses the same saves as the original game. Your careers should
  carry on, now with the fixes, but back up the card first all the same.
  A Lite career also loads back on the original disc: Lite holds only
  changes that keep the save as the original game has it.
- **Classic** works the same way: it uses the original game's saves,
  your careers carry on, and a Classic career loads back on the original
  disc.
- **Full** and **Max** each have their own save slots on the memory
  card, so the original game, Full and Max never see each other's
  careers. **Both need a new career.** The third tier makes the save
  bigger, so careers from the original game, Lite or Classic won't load
  on them. Those careers stay safe on the card for the game they came from.
  - Coming from 0.11.0: nobody has loaded a 0.11.0 career on 0.12.0
    yet. The match changes store nothing in a save, so a career in
    progress should carry on and play differently from its next
    match. Back up your memory card first, and tell us how it goes.
    In a Lite or Classic career, computer clubs' players tire over
    the season again, as in the original game.
  - Coming from 0.10.0: nobody has loaded a 0.10.0 career on 0.11.0
    yet. Back up your memory card first, and tell us how it goes. If a
    Full or Max career hangs on the October scene of its first season,
    load a memory card save from before that turn on the 0.11.0 disc: a
    save state keeps the old disc's code and hangs again.
  - Coming from 0.9.0: nobody has loaded a 0.9.0 career on 0.10.0 yet.
    Back up your memory card first, and tell us how it goes. Full's two
    new balance changes and Max's world ranking rules are made for a
    whole career, so a new career is the best way to play them.
  - Coming from 0.7.0: **Full and Max need a new career on 0.8.0.** The
    new sponsors, the sponsor eras and the lower cups' new brackets
    change what a career holds. Don't load a 0.7.0 Full or Max career on
    0.8.0: it uses the same save slots and the game won't stop you.
  - Coming from 0.1.0: **Full and Max need a new career on 0.2.0.** The
    real names and grounds change the clubs' data, so don't load a
    0.1.0 career on 0.2.0, even though it uses the same save slots. The
    game won't stop you, so delete old careers once you've moved on.
  - The mod is still in testing and new versions come out often. Any
    version may need a new career; the changelog says when.
  - Coming from the 0.1.0 betas: the beta's Full is now Max and uses the
    same save slots, so a beta.3 Full career may load on Max (not tested;
    a new career is safest). Careers from beta.2 or earlier won't load.
  - Full and Max share one VS data slot, since a VS team is the same on
    both.
- Importing players from *Virtua Pro Football* still works in every
  edition. In Classic, Full and Max, an imported player who matches a
  legend's name, nation and position becomes that legend
  ([LEGENDS.md](LEGENDS.md)).

### Widescreen (optional)

The `widescreen` folder has a PCSX2 patch for each edition that shows
matches in 16:9 without stretching (you see more of the pitch at the
sides), and keeps the menus and the match HUD at their normal shape in
the middle of the screen. The intro and event movies stay stretched.

| Edition | Widescreen file |
|---|---|
| Lite | `SLES-54151_CRC-LITE-AFTER-BUILD.pnach` |
| Classic | `SLES-54151_CRC-CLASSIC-AFTER-BUILD.pnach` |
| Full | `SLES-54151_CRC-FULL-AFTER-BUILD.pnach` |
| Max | `SLES-54151_CRC-MAX-AFTER-BUILD.pnach` |

1. In PCSX2, open **Tools → Open Data Directory**, then the `patches`
   folder (create it if it isn't there).
2. Copy the file for your edition into it. You can copy all four.
3. Right-click the patched game in PCSX2's game list, choose
   **Properties → Patches**, and tick **Widescreen 16:9**.
4. Boot the game. PCSX2 switches to 16:9 by itself.

It's the same widescreen patch as for the original game, under each
edition's new name; that patch only works on the original disc.

### Things to know

- **Savestates don't carry over** between the original and a patched
  disc. Save to the memory card in-game instead.
- **PCSX2 sees each patched disc as a different game.** Your per-game
  settings and any other `.pnach` cheats or patches for the original
  won't load on it automatically. The original's code is `3CB245D5`;
  Lite's is `CRC-LITE-AFTER-BUILD`, Classic's `CRC-CLASSIC-AFTER-BUILD`, Full's `CRC-FULL-AFTER-BUILD` and
  Max's `CRC-MAX-AFTER-BUILD` (also in `HASHES.txt`).
- Some changes show up only at certain times. The season plan, for
  example, can only be set at the start of a season.
- **Classic, Full and Max have the crests, badges, match pictures and
  league logos of the sister project
  [LMAST-Realism](https://github.com/NexxusDrakoMultimedia/LMAST-Realism)
  on the disc**, so they show without PCSX2's texture replacement. Its
  kits and the opening film's pictures aren't on the disc: for those,
  use the Realism pack in PCSX2 as before. Lite has none of Realism's
  pictures.

## The Japanese release

LMASTER also patches the Japanese release, *Pro Soccer Club o
Tsukurou! Europe Championship* (SLPM-66316). Its four patches are in
the `Japan` folder of the zip, one for each edition, named like
`LMASTER-Mod-<version>-Japan-Full.xdelta`. Each edition makes the same
changes as on the European disc. Patch and play just as in Steps 1 to
3, with the Japanese disc image and these values.

**The disc image** is the one listed by
[Redump](https://redump.info/disc/30266/) (SLPM-66316, version 1.05).
It must be **3,772,416,000 bytes**, and its fingerprint must match one
of these:

| Fingerprint | Value |
|---|---|
| CRC-32 | `c36152a8` |
| MD5 | `3eb68601f49da3f915a0634836d2e68f` |
| SHA-1 | `b3a2636b406a93740fe9f5917453e01381298d7e` |

**What's different on the Japanese disc:**

- The game is in Japanese. In Classic, Full and Max the clubs, nations,
  competitions and grounds get their real names in katakana, and the
  Team Stats page is in Japanese. So are three lines of the restored
  scenes, and in Full and Max the third tier's rules. Claude wrote
  them all, and nobody on the project reads Japanese, so they're
  unchecked. If you read Japanese, please tell us what's wrong
  ([TESTING.md](TESTING.md#the-japanese-release)).
- The modern font draws the kana and kanji in Noto Sans JP, and the
  letters and numbers in Roboto Condensed.
- LMASTER's own screens (the intro, the title banner and the credits)
  are in English.
- **There is no widescreen patch** for the Japanese disc.
- The Japanese game has no *Virtua Pro Football* import. It already
  offers its player editor at the start of a year, in every edition.
- Saves work as on the European disc. Lite and Classic use the original
  Japanese game's saves. Full and Max each have their own save slots,
  and each needs a new career.
- PCSX2 sees each patched disc as a different game. Lite's code is
  `CRC-JAPAN-LITE-AFTER-BUILD`, Classic's `CRC-JAPAN-CLASSIC-AFTER-BUILD`, Full's `CRC-JAPAN-FULL-AFTER-BUILD` and Max's
  `CRC-JAPAN-MAX-AFTER-BUILD` (also in `HASHES.txt`).

Only Full's third tier has been tried in the game on the Japanese disc
so far: a career starts, reaches the opening playoffs, saves and loads.
Every other change on it is checked with tools only, so treat all of it
as *(needs extra testing)*.

## The tools (optional)

Each release also has a second download, `LMASTER-Tools-0.12.0.zip`: the mod editor, the save editor and the
randomizer as Windows programs that need no Python. You don't need them
to play the mod. The download's own `README.md` ([TOOLS.md](TOOLS.md)
here) says how to start.

## Reporting a problem

Found a bug, a crash, or something that doesn't look right? Please
[open an issue](https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/issues)
and tell us:

- which edition (Lite, Classic, Full or Max), version (0.12.0) and disc
  (European or Japanese),
- what you were doing, and what happened,
- a screenshot if you can,
- if you built your own disc with LMAST-Reverse's mod editor rather
  than a release patch, the `.manifest.json` file Build disc wrote
  beside it. It names every change that disc makes, so we can build the
  same one.

Reports that a change works are just as useful, especially for the ones
marked *(needs extra testing)* in the [changelog](CHANGELOG.md).
[TESTING.md](TESTING.md) lists what each edition still needs tested,
and what to look for. `TESTING.html` in the zip is the same list as a
sheet: open it in your browser, pick your edition and disc, tick each
check as you play, and copy the report it writes for you.

---

## Credits

**LMASTER Mod** by **Pyra Drake** of
**[Nexxus Drako Multimedia](https://github.com/NexxusDrakoMultimedia)**.

- Reverse engineering, mod design and testing: Pyra Drake / Nexxus Drako
  Multimedia, through the
  [LMAST-Reverse](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse)
  project. The reverse engineering was done with Claude (Anthropic).
- *Let's Make a Soccer Team!* © SEGA. This is an unofficial fan
  project. It isn't made, endorsed or supported by SEGA, and it
  contains none of the game's files.
- Widescreen patch from LMAST-Reverse.
- Disc fingerprints from [Redump](https://redump.info/).
- On the Japanese disc, the kana and kanji are drawn with Noto Sans JP
  ([SIL Open Font License 1.1](https://openfontlicense.org/)).

See [CREDITS.md](CREDITS.md) for more.

## AI use

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="badges/AI-X-dark.svg">
  <img src="badges/AI-X-light.svg" alt="0RWX AI:X, AI made" height="48">
</picture>

<sub>[0RWX](https://0rwx.com/) badge by
[Namtao Productions](https://www.namtao.com/),
[CC0](https://creativecommons.org/publicdomain/zero/1.0/).</sub>

This project follows the [0RWX](https://0rwx.com/) framework at level
**EXECUTE (AI:X)**, which 0RWX calls AI made. Claude (by Anthropic,
Claude Opus 5.5, Claude Opus 5.6 and Claude Sonnet 5.5) did most of the making: the
reverse engineering in LMAST-Reverse, the build script, and this README,
the changelog, the testing list and the release guide. I'm Pyra Drake: I
designed the mod, decided what goes in and what gets thrown out, and test
it in PCSX2.

I'm not anti-AI, and I'm not pro-AI either. I'm pro choice: you get to
decide what you're comfortable with, and this disclosure is here to help
you do that. If generative AI really isn't your thing, that's fair, and
this project probably isn't for you. And if you're bringing far-right
politics along, this isn't the place for you either.

## Disclaimer

**DISCLAIMER:** This project is a non-profit, fan-made modification and
is not affiliated with or endorsed by SEGA, Adidas, or any football
competition, league, club, federation, manager, chairman, or player.

## License

Copyright © 2026 Nexxus Drako Multimedia.

The LMASTER Mod patches, tools and documents are free software under the
**GNU General Public License, version 3 or (at your option) any later
version** (GPL-3.0-or-later). See [LICENSE](LICENSE). The game itself
is not covered by this license and remains SEGA's. There are three
exceptions in this repository. The font in [fonts/](fonts/), Roboto
Condensed, keeps its own [Apache License 2.0](fonts/LICENSE-Apache-2.0.txt)
(it is compatible with the GPL-3.0-or-later, and is not part of a
release). The [0RWX](https://0rwx.com/) badges in [badges/](badges/) are
public domain
([CC0](https://creativecommons.org/publicdomain/zero/1.0/)). The
Nexxus Drako Multimedia and Nexxus Drako Gaming logos in
[logos/](logos/) are © Nexxus Drako
Multimedia, all rights reserved: they are here only so the mod can
show its sponsor Easter egg, and may not be reused.

## For maintainers

How releases are built and numbered: [docs/RELEASING.md](docs/RELEASING.md).
The editions, groups and switches this release is built from are
described in LMAST-Reverse's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/DOC/LMASTER_MOD.md#the-switch-levels).
