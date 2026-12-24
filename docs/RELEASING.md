<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Nexxus Drako Multimedia -->

# Releasing the LMASTER Mod

For the maintainer. Players want the [README](../README.md).

## How the repo fits together

| File | Holds |
|---|---|
| `VERSION` | the release's version, one line |
| `release.toml` | the LMAST-Reverse and LMAST-Realism commits to build from, the two vanilla discs' hashes (PAL and Japanese, `[[disc]]`), and the editions with their `patch_disc.py --mod` groups |
| `CHANGELOG.md` | what each release changes, in players' words ([Keep a Changelog](https://keepachangelog.com/en/1.1.0/)) |
| `TESTING.md` | what each edition still needs tested in PCSX2, for the current version |
| `TESTING.html` | the testing sheet: `TESTING.md`'s checks as a page testers tick in a browser, by edition and disc, with a report to copy; also published as an artifact |
| `TOOLS.md` | the guide of the standalone tools, their zip's `README.md` |
| `LEGENDS.md` | the player editor's 100 legends and how to make one, for players |
| `tools/build_release.py` | builds, checks, hashes and zips a release |
| `README.md`, `CHANGELOG.md`, `TESTING.md`, `TESTING.html`, `LEGENDS.md`, `LICENSE` | copied into every release zip |
| `docs/social/` | the opening posts of the mod's Discord and Neoseeker threads |

The mod's code lives in LMAST-Reverse; this repo only decides **which
commit** and **which switches** make a release, and packages it. No disc
image, game file or `.xdelta` is ever committed here (`.gitignore`).
Patches go on the GitHub release.

## Version numbers

[Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html),
`MAJOR.MINOR.PATCH[-PRERELEASE]`, read for a game mod as:

| Bump | When | Example |
|---|---|---|
| MAJOR | saves from the last version no longer work, or an edition's save folders change | 1.0.0 → 2.0.0 |
| MINOR | new fixes, restorations or gameplay changes; old saves still load | 0.1.0 → 0.2.0 |
| PATCH | a correction to an existing change, nothing new | 0.1.0 → 0.1.1 |
| `-beta.N` | 0.1.0 only (see below): a testing build before that version was final, N bumped for each new test build | 0.1.0-beta.1 → 0.1.0-beta.2 → 0.1.0 |

While the major number is 0 the mod is still in testing, and any
release may change things. 1.0.0 is the first release you'd call
finished: Nexxus's call, made when the testing, the features and the
reverse engineering feel essentially complete, not a checklist. One
thing is required whatever else is left: every switch works on the
Japanese release (SLPM-66316) too (Nexxus's choice, 2026-11-01; the
work is in LMAST-Reverse's `TODO.md` section 8). Until then a change that would be MAJOR (a save break, new
save folders) bumps MINOR instead: 0.1.0 → 0.2.0, never 1.0.0. Git tags are the version with a `v`: `v0.1.0-beta.1`.

`-beta.N` versions were used only up to 0.1.0 (0.1.0-beta.1 to
beta.3). Since then every release is treated as unstable, as any 0.x
version is, so there are no `-beta` versions: test builds of the next
version are shared privately and aren't tagged or published, and only
the final build gets the version's tag and GitHub release. While betas
were used, each new test build only bumped the `-beta.N` number,
whatever it added or broke, so 0.1.0-beta.3 followed beta.2 with new
features and a save break. A save break gets a warning at the top of its
CHANGELOG section and a line in the README's saves section.

## Making a release

1. **Pick the LMAST-Reverse commit.** Commit and push the work there
   first, so the release links to code anyone can see. Put its full hash
   in `release.toml` under `[source] commit`, and in the README's links
   to LMAST-Reverse's `DOC/LMASTER_MOD.md`, so they show the version of
   that document this release was built from. Do the same for
   LMAST-Realism under `[realism] commit`, if its pictures have changed:
   the build refuses to run unless the clone beside LMAST-Reverse is at
   that commit, and stops if an edition leaves the pictures out.
2. **Set the version** in `VERSION`.
3. **Update `CHANGELOG.md`.** Move what's under `## [Unreleased]` into a
   new `## [<version>] - <YYYY-MM-DD>` section (the build refuses to run
   without one), name the LMAST-Reverse commit, and add the compare link
   at the bottom. Write for players: what they'll notice, not addresses.
   Note which edition has each change, and mark anything not yet tested
   in PCSX2 *(needs extra testing)*; drop the mark once a test confirms it.
4. **Update `TESTING.md`.** Set the version and the LMAST-Reverse
   commit in its opening lines (the build refuses to run if either
   doesn't match `VERSION` and `release.toml`). Then bring its checks up
   to date from LMAST-Reverse at that commit, never from memory: the
   LMASTER and widescreen sections of its `TESTING.md`, and every row of
   `DOC/LMASTER_MOD.md`'s status that isn't yet tested in the game. Drop
   checks that have been confirmed since, add one for each new
   *(needs extra testing)* change, and file each under the editions
   that have it (the switch-level table in `LMASTER_MOD.md` says which).

   Then rewrite **`TESTING.html`**, the testing sheet, from the new
   `TESTING.md`: every check, under the same editions and disc, with
   "New in" marking the version's new ones, and the version in its
   `<title>` (`LMASTER <version> testing`), its headings, its report and
   its storage keys (`lmaster-<version>-...`), so marks from an older
   sheet don't carry over. The build refuses to run if its title names
   another version. Publish it as a new artifact titled
   `LMASTER <version> testing`, declaring the `artifact` capability (it
   saves testers' marks to the page), and give the user its link to
   share. The same file goes in the zip, where marks stay in the
   tester's browser.
5. **Update the README**: the version (it appears in file names
   throughout), any step that changes, and each edition's PCSX2 CRC in the
   widescreen table and "Things to know", and the Japanese editions' in
   "The Japanese release". The first release with the Japanese editions
   also removes that section's "New in the next version" note, and the
   same words in `TESTING.md`'s Japanese section. The CRCs change
   whenever an edition changes the game's program; take them from
   `HASHES.txt` after a first build, then build again.
6. **Build:**

   ```bash
   python tools/build_release.py "<PAL Redump .iso>" "<Japanese Redump .iso>"
   ```

   One image per `[[disc]]` of `release.toml`, in its order: the PAL
   disc, then the Japanese one. Every edition is built for each, so a
   release has eight patches. The Japanese ones go in a `Japan` folder of
   the release (each disc's `folder`) and carry `Japan` in their names
   (`Japan/LMASTER-Mod-<version>-Japan-Full.xdelta`), and their editions
   build with `--dat DAT_JP` (each disc's `dat`).

   The title banner, `modern-font` and `modern-badges` draw with Roboto
   Condensed, which `patch_disc.py` finds in this repo's `fonts` folder
   (Apache License 2.0, with its licence beside it). On the Japanese disc
   `modern-font` also draws the kana and kanji with Noto Sans JP
   (`NotoSansJP[wght].ttf`), which it finds among the system's fonts
   (Windows: the installed fonts), so install it before a build. `nexxus-sponsors`
   takes its pictures from this repo's `logos` folder. The build refuses
   to run an edition that leaves any of them out, and passes `VERSION` on
   as the banner's version.

   It refuses to build if either disc isn't its Redump dump, LMAST-Reverse
   isn't at the pinned commit or has uncommitted changes, `VERSION` isn't
   a valid semantic version, `CHANGELOG.md` has no section for it,
   `TESTING.md` names another version or commit, `TESTING.html` is
   missing or for another version, or an edition includes
   a test-only switch (`skip-tutorial`, `launcher`). For each edition it builds the disc,
   makes the patch, re-applies the patch and checks the result matches
   the built disc, and, if `xdelta3` is installed, applies it with
   xdelta3 too. `--keep-isos` keeps the built discs in `build/` for
   testing in PCSX2. The log is `build/build.log`.

   Each edition also gets `manifest-<edition>.json` in the release
   folder (`Japan/manifest-japan-<edition>.json` for the Japanese disc), made by LMAST-Reverse's `SRC/manifest.py` with no date, so
   building the release again gives the same file: the switches the
   edition turns on, the seed, the tools commit, every write of the
   build with the switch that made it, the patch's SHA-256, the disc it
   applies to and the executable's PCSX2 CRC. Only the PAL editions get a
   widescreen patch: LMAST-Reverse's `PNACH/` has none for the Japanese
   disc. The build checks each
   against the edition in `release.toml` and the pinned commit, checks
   that every write names its switch, puts the `manifest.py changes`
   report into `build/build.log`, and refuses to run if the pinned
   commit's `SRC/manifest.py` has no `changes` command (a pin before
   LMAST-Reverse `0808c3c`). `python SRC/manifest.py show <file>` in
   LMAST-Reverse prints what an edition changes from the retail game, and
   `changes <file>` what each switch wrote.
   Last, the build packs the standalone tools (the mod editor, the save
   editor and the randomizer) with LMAST-Reverse's `SRC/makeexe.py` into
   `dist/LMASTER-Tools-<version>.zip`, a download of its own. That needs
   PyInstaller, Pillow and capstone in the Python that runs the build
   (`pip install pyinstaller pillow capstone`), and a pin whose `SRC/`
   has `makeexe.py`; the build checks both before it starts.
   `--tools-only` makes just that zip, with no disc image.
7. **Test** every edition in PCSX2, on both discs: boot, start a career,
   save, load. Unzip the tools and start each program once.
8. **Commit and tag:**

   ```bash
   git commit -am "Release 0.1.0-beta.1"
   git tag -a v0.1.0-beta.1 -m "LMASTER Mod 0.1.0-beta.1"
   git push origin main v0.1.0-beta.1
   ```

9. **Publish** a GitHub release from the tag, attaching
   `dist/LMASTER-Mod-<version>.zip`, `dist/LMASTER-Tools-<version>.zip`
   and their `.sha256` files. Paste that
   version's CHANGELOG section as the notes. Tick **Set as a pre-release**
   for a `-beta` version.

   ```bash
   gh release create v0.1.0-beta.1 dist/LMASTER-Mod-0.1.0-beta.1.zip dist/LMASTER-Mod-0.1.0-beta.1.zip.sha256 dist/LMASTER-Tools-0.1.0-beta.1.zip dist/LMASTER-Tools-0.1.0-beta.1.zip.sha256 --prerelease --title "LMASTER Mod 0.1.0-beta.1 (testing)" --notes-file <notes.md>
   ```

10. **Announce** it once the release is up, so the links work: an update
    post on Discord and in the Neoseeker thread, from the CHANGELOG
    section, with any save warning first. Update the Neoseeker opening
    post's version line, and the opening posts in
    [`docs/social/`](social/README.md) if the release changes what they
    say.

## Adding an edition

Add an `[[edition]]` table to `release.toml` with a `name` and a `mod`
(any `patch_disc.py --mod` value, comma-separated switches allowed), and
a row for it in the README's edition table. The editions, groups and
switches `--mod` takes are listed in LMAST-Reverse's
[`DOC/LMASTER_MOD.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/main/DOC/LMASTER_MOD.md#the-switch-levels).
