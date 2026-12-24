# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Nexxus Drako Multimedia
"""Build an LMASTER Mod release: one xdelta patch per edition and disc,
checked, hashed and zipped with the player docs.

release.toml names the discs (the PAL release and the Japanese release,
each a Redump image) and the editions. For each disc and each edition it
runs LMAST-Reverse's patch_disc.py on the vanilla image, makes a VCDIFF
(xdelta3-format) patch with vcdiff.py, applies that patch again to a
scratch image and checks the result matches the built disc byte for byte (by SHA-1), then records the
patched disc's hashes. If xdelta3 is on PATH, the patch is also applied
with it, so a release is known to work in the patchers players use.

For a disc with `widescreen = true` (PAL; LMAST-Reverse's PNACH/ has no
patch for the Japanese release) it also writes LMAST-Reverse's widescreen
patch for each edition under the edition's own PCSX2 CRC, after checking
that none of the patch's writes is at or next to a byte the edition
changed in SLES_541.51.

For every edition of every disc it writes a build manifest
(LMAST-Reverse's SRC/manifest.py): the switches
the edition turns on, the seed, the tools commit, every write of the build
with the switch that made it, the patch's SHA-256, the disc it applies to
and the executable's PCSX2 CRC, with no date so that building the release
again gives the same file. Each is checked with `manifest.py check`
against the edition in release.toml and the pinned commit, its CRC against
the one the build found, and every write must name its switch; its
`manifest.py changes` report goes into build/build.log.

It also packs LMAST-Reverse's mod editor, save editor and randomizer as
Windows programs that need no Python (its SRC/makeexe.py, which checks
every packed tool against Python) and zips them on their own, with what
they need to build an edition: VERSION, fonts/ and logos/ of this repo and
the pinned LMAST-Realism's pictures, so a run string gives everyone the
same disc. They are not in the mod's zip: the programs aren't signed, and
a virus scanner that dislikes them must not stop anyone getting the patch.

Usage (from this repo's root):
    python tools/build_release.py <pal.iso> <japan.iso> [--keep-isos] [--allow-dirty]
    python tools/build_release.py --tools-only [--allow-dirty]
One image per [[disc]] of release.toml, in its order. --tools-only makes
only the tools' zip.

Writes build/ (scratch, git-ignored) and dist/ (git-ignored):
    dist/LMASTER-Mod-<version>/            the folder players get
        LMASTER-Mod-<version>-Full.xdelta   PAL, one per edition
        widescreen/SLES-54151_<CRC>.pnach   one per PAL edition, comments stripped
        manifest-<edition>.json             one per PAL edition, see SRC/manifest.py
        Japan/                              the Japanese release (its disc's `folder`)
            LMASTER-Mod-<version>-Japan-Full.xdelta   one per edition
            manifest-japan-<edition>.json             one per edition
        README.md  CHANGELOG.md  TESTING.md  LEGENDS.md  LICENSE
        TESTING.html the testing sheet: TESTING.md's checks to tick in a browser
        HASHES.txt   the discs players need, and what each patch makes
        SHA256SUMS   sha256sum -c format, for the files in the folder
    dist/LMASTER-Mod-<version>.zip         that folder, zipped
    dist/LMASTER-Mod-<version>.zip.sha256
    dist/LMASTER-Tools-<version>/          the standalone tools
        README.md                          TOOLS.md
        LMAST-Tools/                       editor.exe, saveeditor.exe, randomizer.exe
        LMASTER-Mod/, LMAST-Realism/       found beside LMAST-Tools/ by a build
        SHA256SUMS
    dist/LMASTER-Tools-<version>.zip, .zip.sha256
Python 3.11+ (tomllib) on Windows, with PyInstaller, Pillow and capstone
for the tools; the rest is the standard library.
"""
import hashlib
import importlib.util
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time
import tomllib
import zipfile
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = "LMASTER-Mod"
TOOLS = "LMASTER-Tools"
TEST_SWITCHES = ("skip-tutorial", "launcher")
# semver.org's own regular expression, without the build-metadata group's names.
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
                    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)"
                    r"(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
                    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$")
PLAYER_DOCS = ("README.md", "CHANGELOG.md", "TESTING.md", "TESTING.html", "LEGENDS.md",
               "LICENSE")
VANILLA_CRC = "3CB245D5"
# PCSX2's copy of the widescreen patch (the same writes as PNACH/'s, with
# PCSX2's game title and author); its // comments are stripped on release.
WIDESCREEN = os.path.join("PNACH", "pcsx2", "SLES-54151_%s.pnach" % VANILLA_CRC)
PNACH_WRITE = re.compile(r"^patch=\d+,EE,([0-9a-fA-F]+),(byte|short|word|double|bytes),([0-9a-fA-F]+)")
PNACH_SIZES = {"byte": 1, "short": 2, "word": 4, "double": 8}
# A // at a line's start or after a space, so a URL's :// is left alone.
PNACH_COMMENT = re.compile(r"(^|\s)//.*")


def fail(msg):
    raise SystemExit("error: " + msg)


def hashes(path, label=None):
    """Size, CRC-32, MD5, SHA-1 and SHA-256 of a file, in one pass."""
    crc, md5, sha1, sha256 = 0, hashlib.md5(), hashlib.sha1(), hashlib.sha256()
    size, done_at = os.path.getsize(path), time.time()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 24):
            crc = zlib.crc32(chunk, crc)
            md5.update(chunk)
            sha1.update(chunk)
            sha256.update(chunk)
    if label and size > 1 << 28:
        print("  hashed %s in %.0f s" % (label, time.time() - done_at))
    return {"size": size, "crc32": "%08x" % crc, "md5": md5.hexdigest(),
            "sha1": sha1.hexdigest(), "sha256": sha256.hexdigest()}


def run(cmd, cwd, log):
    """Run a command, echo it and its output, and keep both in the build log."""
    print("$ " + " ".join(cmd))
    log.write("$ %s\n" % " ".join(cmd))
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace")
    out = p.stdout + p.stderr
    log.write(out + "\n")
    log.flush()
    if p.returncode:
        print(out)
        fail("%s exited with %d (see build/build.log)" % (cmd[1], p.returncode))
    return out


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True,
                          check=True).stdout.strip()


def load_config():
    with open(os.path.join(ROOT, "release.toml"), "rb") as f:
        cfg = tomllib.load(f)
    with open(os.path.join(ROOT, "VERSION")) as f:
        version = f.read().strip()
    if not SEMVER.match(version):
        fail("VERSION %r is not a semantic version (semver.org)" % version)
    for ed in cfg["edition"]:
        bad = set(ed["mod"].split(",")) & set(TEST_SWITCHES)
        if bad:
            fail("edition %s includes test-only switch %s" % (ed["name"], ", ".join(bad)))
    discs = cfg.get("disc") or []
    if not discs:
        fail("release.toml names no [[disc]]")
    for d in discs:
        # The folder inside the release that holds the disc's patches and
        # manifests: "" for the top (PAL), "Japan" for the Japanese release.
        folder = d.get("folder")
        if not isinstance(folder, str) or folder.strip("/\\") != folder or ".." in folder:
            fail("[[disc]] %s needs a plain `folder` (\"\" for the release's top)" % d["id"])
    for key in ("id", "label", "folder"):
        values = [d[key] for d in discs]
        if len(set(values)) != len(values):
            fail("two [[disc]] tables share the %s %r" % (key, values))
    return cfg, version


def check_changelog(version):
    with open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8") as f:
        if "## [%s]" % version not in f.read():
            fail("CHANGELOG.md has no '## [%s]' section; add one before releasing" % version)


def check_testing(version, cfg):
    # TESTING.md's opening names the version and the LMAST-Reverse commit
    # its checks were brought up to date for.
    with open(os.path.join(ROOT, "TESTING.md"), encoding="utf-8") as f:
        text = f.read()
    if "**LMASTER Mod %s**" % version not in text:
        fail("TESTING.md isn't for version %s; update it before releasing" % version)
    if "/commit/%s" % cfg["source"]["commit"] not in text:
        fail("TESTING.md doesn't name LMAST-Reverse %s; update it before releasing"
             % cfg["source"]["commit"][:7])
    # TESTING.html, the testing sheet, is rewritten from TESTING.md for each
    # version; its title names the version it was made for.
    path = os.path.join(ROOT, "TESTING.html")
    if not os.path.isfile(path):
        fail("TESTING.html is missing; make the testing sheet before releasing")
    with open(path, encoding="utf-8") as f:
        if "<title>LMASTER %s testing</title>" % version not in f.read():
            fail("TESTING.html isn't for version %s; update the testing sheet before releasing"
                 % version)


def check_source(cfg, allow_dirty):
    repo = os.path.normpath(os.path.join(ROOT, cfg["source"]["lmast_reverse"]))
    if not os.path.isfile(os.path.join(repo, "SRC", "patch_disc.py")):
        fail("no LMAST-Reverse checkout at %s (release.toml [source])" % repo)
    head = git(repo, "rev-parse", "HEAD")
    if head != cfg["source"]["commit"]:
        fail("LMAST-Reverse is at %s, release.toml pins %s" % (head[:12], cfg["source"]["commit"][:12]))
    if git(repo, "status", "--porcelain", "--untracked-files=no") and not allow_dirty:
        fail("LMAST-Reverse has uncommitted changes; commit them or pass --allow-dirty")
    return repo, head


def check_realism(cfg, repo, allow_dirty):
    """The LMAST-Realism commit release.toml pins, or None without [realism]."""
    if "realism" not in cfg:
        return None
    pack = os.path.normpath(os.path.join(ROOT, cfg["realism"]["path"]))
    # patch_disc.py looks for the pack beside LMAST-Reverse, not where we say.
    if pack != os.path.normpath(os.path.join(repo, "..", "LMAST-Realism")):
        fail("release.toml [realism] path must be LMAST-Realism beside LMAST-Reverse")
    if not os.path.isdir(os.path.join(pack, ".git")):
        fail("no LMAST-Realism checkout at %s (release.toml [realism])" % pack)
    head = git(pack, "rev-parse", "HEAD")
    if head != cfg["realism"]["commit"]:
        fail("LMAST-Realism is at %s, release.toml pins %s" % (head[:12], cfg["realism"]["commit"][:12]))
    if git(pack, "status", "--porcelain", "--untracked-files=no") and not allow_dirty:
        fail("LMAST-Realism has uncommitted changes; commit them or pass --allow-dirty")
    return head


def check_vanilla(path, disc):
    print("Checking the vanilla %s disc %s" % (disc["title"], path))
    got = hashes(path, "the vanilla %s disc" % disc["title"])
    for key in ("size", "crc32", "md5", "sha1"):
        if got[key] != disc[key]:
            fail("vanilla %s disc %s is %s, Redump's is %s: not the Redump dump (%s)"
                 % (disc["title"], key, got[key], disc[key], disc["redump"]))
    return got


def xdelta3_check(vanilla, patch, want_sha1, scratch, log):
    exe = shutil.which("xdelta3")
    if not exe:
        print("  xdelta3 not on PATH: skipping the cross-check")
        return "not run (xdelta3 not installed)"
    run([exe, "-d", "-f", "-s", vanilla, patch, scratch], ROOT, log)
    sha1 = hashes(scratch)["sha1"]
    os.remove(scratch)
    if sha1 != want_sha1:
        fail("xdelta3 made %s from %s, expected %s" % (sha1, patch, want_sha1))
    return "passed"


def executable(iso, repo):
    """SLES_541.51 from a disc image, read with LMAST-Reverse's ISO9660 walker."""
    sys.path.insert(0, os.path.join(repo, "SRC"))
    from extract_disc import walk_iso
    with open(iso, "rb") as f:
        e = next(e for e in walk_iso(f) if e.path.upper().startswith("SLES_541.51"))
        f.seek(e.extent * 2048)
        return f.read(e.size)


def changed_addresses(old, new):
    """EE memory addresses of the bytes that differ between two copies of the
    executable, through its PT_LOAD program headers."""
    if len(old) != len(new):
        fail("the edition's SLES_541.51 changed size; check the widescreen patch by hand")
    phoff, = struct.unpack_from("<I", old, 0x1c)
    phnum, = struct.unpack_from("<H", old, 0x2c)
    loads = []
    for i in range(phnum):
        kind, off, vaddr, _, filesz = struct.unpack_from("<5I", old, phoff + 32 * i)
        if kind == 1:
            loads.append((off, vaddr, filesz))
    return {vaddr + i - off for i in range(len(old)) if old[i] != new[i]
            for off, vaddr, filesz in loads if off <= i < off + filesz}


def pnach_writes(text):
    """(start, end) of every EE write in a .pnach."""
    out = []
    for line in text.splitlines():
        m = PNACH_WRITE.match(line.strip())
        if m:
            start = int(m[1], 16)
            size = len(m[3]) // 2 if m[2] == "bytes" else PNACH_SIZES[m[2]]
            out.append((start, start + size))
    return out


def strip_comments(text):
    """The .pnach without its // comments, whole-line or trailing, and with
    the blank lines they leave squeezed to one."""
    lines = []
    for line in text.splitlines():
        line = PNACH_COMMENT.sub("", line).rstrip()
        if line or (lines and lines[-1]):
            lines.append(line)
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def write_widescreen(vanilla_exe, iso, crc, repo, out_dir):
    """The widescreen patch under the edition's CRC, if none of its writes is
    at or within 64 bytes of a byte the edition changed; returns the line
    HASHES.txt gives it."""
    with open(os.path.join(repo, WIDESCREEN), encoding="utf-8") as f:
        text = strip_comments(f.read())
    changed = changed_addresses(vanilla_exe, executable(iso, repo))
    writes = pnach_writes(text)
    clash = sorted(a for a in changed for lo, hi in writes if lo - 64 <= a < hi + 64)
    if clash:
        fail("the widescreen patch writes at or next to %d byte(s) the edition changed (first 0x%x)"
             % (len(clash), clash[0]))
    text = text.replace("(%s)" % VANILLA_CRC, "(%s, LMASTER Mod)" % crc, 1)
    folder = os.path.join(out_dir, "widescreen")
    os.makedirs(folder, exist_ok=True)
    name = "SLES-54151_%s.pnach" % crc
    with open(os.path.join(folder, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return "widescreen/%s (its %d writes miss all %d changed program bytes)" % (
        name, len(writes), len(changed))


def disc_tag(disc, ed):
    """The edition's name with the disc's label, as file names carry it:
    "Full" for PAL, "Japan-Full" for the Japanese release."""
    return "-".join(p for p in (disc["label"], ed["name"]) if p)


def make_manifest(ed, disc, version, repo, build, out_dir, tag, patch, patch_disc_out, source,
                  crc, log):
    """Write manifest-<edition>.json (manifest-japan-<edition>.json for the
    Japanese release) beside the edition's patch with LMAST-Reverse's
    manifest.py, then check it: it must hold exactly the edition's `mod` (and
    `--version`), name the pinned commit unless `source["commit"]` is None
    (--allow-dirty), and carry the executable CRC the build found."""
    path = os.path.join(out_dir, "manifest-%s.json" % disc_tag(disc, ed).lower())
    # manifest.py reads the executable's CRC from patch_disc.py's own output.
    log_path = os.path.join(build, tag + ".patch_disc.txt")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write(patch_disc_out)
    py = sys.executable
    run([py, "SRC/manifest.py", "make", path, "--mod", ed["mod"], "--version", version,
         "--no-date", "--patch", patch, "--log", log_path,
         "--vanilla-sha1", source["sha1"], "--vanilla-redump", source["redump"]], repo, log)
    check = [py, "SRC/manifest.py", "check", path, "--mod", ed["mod"], "--version", version]
    if source["commit"]:
        check += ["--commit", source["commit"]]
    run(check, repo, log)
    os.remove(log_path)
    with open(path, encoding="utf-8") as f:
        m = json.load(f)
    name = disc_tag(disc, ed)
    got = m.get("executable_crc")
    if got != crc:
        fail("%s's manifest names executable CRC %s, the build found %s" % (name, got, crc))
    # The writes let a bug report's manifest say which switch touched a file
    # (manifest.py changes); every one must be there and credited to a switch.
    writes = m.get("writes") or []
    if not writes:
        fail("%s's manifest lists no writes" % name)
    if any(not w.get("switch") for w in writes):
        fail("%s's manifest has writes with no switch" % name)
    run([py, "SRC/manifest.py", "changes", path], repo, log)   # into build.log
    return len(writes)


def build_edition(ed, disc, version, vanilla, vanilla_exe, repo, build, out_dir, keep, log, source):
    name = disc_tag(disc, ed)
    tag = "%s-%s-%s" % (PROJECT, version, name)
    iso = os.path.join(build, tag + ".iso")
    patch = os.path.join(out_dir, tag + ".xdelta")
    check = os.path.join(build, tag + ".check.iso")
    args = [a.replace("{dat}", disc["dat"]) for a in ed.get("args", [])]
    print("\n== %s, %s disc (--mod %s) ==" % (ed["name"], disc["title"],
                                              " ".join([ed["mod"]] + args)))
    py = sys.executable
    # --version is what the title banner shows; without it the banner would
    # name no version.
    out = run([py, "SRC/patch_disc.py", "patch", vanilla, iso, "--mod", ed["mod"],
               "--version", version] + args, repo, log)
    out_log = out
    if "realism skipped" in out:
        fail("%s left LMAST-Realism's pictures out" % name)
    # modern-font, title-banner and modern-badges draw with Roboto Condensed, which
    # patch_disc.py finds in this repo's fonts folder or the system's fonts (on the
    # Japanese release modern-font also draws the kana and kanji with Noto Sans JP,
    # found in the same places), and nexxus-sponsors needs this repo's logos folder;
    # an edition without them would leave the switch out, with only a note.
    fonts = "Roboto Condensed (RobotoCondensed[wght].ttf)"
    if disc["id"] == "japan":
        fonts += " and Noto Sans JP (NotoSansJP[wght].ttf)"
    for switch in ("modern-font", "title-banner", "modern-badges"):
        if "%s skipped" % switch in out:
            fail("%s left %s out: install %s" % (name, switch, fonts))
    if "nexxus-sponsors skipped" in out:
        fail("%s left nexxus-sponsors out: LMAST-Reverse found no logos (this repo's logos "
             "folder, beside it)" % name)
    crc = re.search(r"PCSX2 CRC of the executable ([0-9A-F]{8})", out)
    if not crc and not disc["widescreen"]:
        fail("%s: patch_disc.py printed no PCSX2 CRC for the executable" % name)
    built = hashes(iso, tag + ".iso")
    run([py, "SRC/vcdiff.py", "make", vanilla, iso, patch], repo, log)
    out = run([py, "SRC/vcdiff.py", "apply", vanilla, patch, check], repo, log)
    if built["sha1"] not in out:
        fail("re-applying %s didn't reproduce the built disc" % patch)
    os.remove(check)
    print("  patch re-applied: result matches the built disc")
    x3 = xdelta3_check(vanilla, patch, built["sha1"], check, log)
    pcsx2_crc = crc.group(1) if crc else VANILLA_CRC
    n = make_manifest(ed, disc, version, repo, build, out_dir, tag, patch, out_log, source,
                      crc.group(1) if crc else None, log)
    print("  manifest-%s.json made and checked (%d writes)" % (name.lower(), n))
    if disc["widescreen"]:
        ws = write_widescreen(vanilla_exe, iso, pcsx2_crc, repo, out_dir)
    else:
        ws = "none (LMAST-Reverse has no widescreen patch for the %s disc)" % disc["title"]
    print("  " + ws if disc["widescreen"] else "  widescreen " + ws)
    if not keep:
        os.remove(iso)
    return {"edition": ed, "disc": disc, "patch": patch, "result": built, "xdelta3": x3,
            "pcsx2_crc": pcsx2_crc, "widescreen": ws}


def disc_folder(out_dir, disc):
    """The folder in the release for the disc's patches, manifests and
    widescreen patches (its `folder`, "" for the release folder itself), made
    if it isn't there."""
    path = os.path.join(out_dir, disc["folder"]) if disc["folder"] else out_dir
    os.makedirs(path, exist_ok=True)
    return path


def write_hashes(path, version, vanillas, results, head, realism, cfg):
    """`vanillas` holds each disc's hashes, in release.toml's order. Each
    patch is named by its path in the release folder (Japan/...)."""
    top = os.path.dirname(path)
    lines = ["LMASTER Mod %s" % version, "",
             "Built from LMAST-Reverse commit %s" % head,
             "(%s/commit/%s)" % (cfg["source"]["upstream"], head)]
    if realism:
        lines += ["with LMAST-Realism commit %s" % realism,
                  "(%s/commit/%s)" % (cfg["realism"]["upstream"], realism)]
    lines += ["", "THE DISCS YOU NEED (before patching): the one your patch is for"]
    for disc, vanilla in zip(cfg["disc"], vanillas):
        lines += ["", "  %s disc: %s" % (disc["title"], disc["name"]),
                  "  Redump: %s" % disc["redump"]]
        lines += ["  %-8s %s" % (k, vanilla[k] if k != "size" else "{:,} bytes".format(vanilla[k]))
                  for k in ("size", "crc32", "md5", "sha1")]
    for r in results:
        res = r["result"]
        lines += ["", "%s EDITION, %s DISC: what %s makes" % (
            r["edition"]["name"].upper(), r["disc"]["title"].upper(),
            os.path.relpath(r["patch"], top).replace(os.sep, "/"))]
        lines += ["  %-8s %s" % (k, res[k] if k != "size" else "{:,} bytes".format(res[k]))
                  for k in ("size", "crc32", "md5", "sha1")]
        lines.append("  PCSX2 CRC %s" % r["pcsx2_crc"])
        lines.append("  widescreen %s" % r["widescreen"])
        lines.append("  checked: re-applied and matched; xdelta3 %s" % r["xdelta3"])
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


def release_files(folder):
    """Every file under the release folder, as "/"-separated relative paths."""
    out = []
    for top, _, files in os.walk(folder):
        out += [os.path.relpath(os.path.join(top, n), folder).replace(os.sep, "/") for n in files]
    return sorted(out)


def write_sha256sums(folder):
    names = [n for n in release_files(folder) if n != "SHA256SUMS"]
    with open(os.path.join(folder, "SHA256SUMS"), "w", newline="\n") as f:
        for n in names:
            f.write("%s  %s\n" % (hashes(os.path.join(folder, n))["sha256"], n))


def zip_folder(folder):
    zpath = folder + ".zip"
    base = os.path.basename(folder)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for n in release_files(folder):
            z.write(os.path.join(folder, n), "%s/%s" % (base, n))
    with open(zpath + ".sha256", "w", newline="\n") as f:
        f.write("%s  %s\n" % (hashes(zpath)["sha256"], os.path.basename(zpath)))
    return zpath


def check_packer(repo):
    """Stop before a long build if the tools can't be packed at its end."""
    if not os.path.isfile(os.path.join(repo, "SRC", "makeexe.py")):
        fail("LMAST-Reverse at the pinned commit has no SRC/makeexe.py (the standalone tools)")
    missing = [m for m in ("PyInstaller", "PIL", "capstone") if not importlib.util.find_spec(m)]
    if missing:
        fail("%s not installed; run: %s -m pip install pyinstaller pillow capstone"
             % (", ".join(missing), sys.executable))


def build_tools(cfg, version, repo, head, log):
    """Pack the standalone tools and zip them with the files their builds look for beside
    their folder; returns the zip's path."""
    print("\n== Standalone tools ==")
    out = os.path.join(ROOT, "dist", "%s-%s" % (TOOLS, version))
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    programs = os.path.join(out, "LMAST-Tools")
    run([sys.executable, "SRC/makeexe.py", "build", programs], repo, log)
    checked = run([sys.executable, "SRC/makeexe.py", "check", programs], repo, log)
    print("  " + checked.strip().splitlines()[-1])
    mod = os.path.join(out, PROJECT)
    os.makedirs(mod)
    shutil.copy2(os.path.join(ROOT, "VERSION"), mod)
    for name in ("fonts", "logos"):
        shutil.copytree(os.path.join(ROOT, name), os.path.join(mod, name))
    if "realism" in cfg:
        # From git, so that no stray file of the checkout is shipped.
        pack = os.path.normpath(os.path.join(ROOT, cfg["realism"]["path"]))
        archive = os.path.join(out, "realism.zip")
        git(pack, "archive", "--format=zip", "-o", archive, cfg["realism"]["commit"],
            "README.md", "textures")
        with zipfile.ZipFile(archive) as z:
            z.extractall(os.path.join(out, "LMAST-Realism"))
        os.remove(archive)
    with open(os.path.join(ROOT, "TOOLS.md"), encoding="utf-8") as f:
        text = f.read().replace("{version}", version).replace("{commit}", head)
    with open(os.path.join(out, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    write_sha256sums(out)
    return zip_folder(out)


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = {a for a in argv[1:] if a.startswith("--")}
    tools_only = "--tools-only" in flags
    if bool(args) == tools_only or flags - {"--keep-isos", "--allow-dirty", "--tools-only"}:
        print(__doc__)
        return 2
    cfg, version = load_config()
    discs = cfg["disc"]
    if len(args) != len(discs) and not tools_only:
        fail("release.toml names %d discs (%s): give one image for each, in that order"
             % (len(discs), ", ".join(d["title"] for d in discs)))
    vanilla_paths = [os.path.abspath(a) for a in args]
    check_changelog(version)
    check_testing(version, cfg)
    repo, head = check_source(cfg, "--allow-dirty" in flags)
    realism = check_realism(cfg, repo, "--allow-dirty" in flags)
    check_packer(repo)
    build = os.path.join(ROOT, "build")
    os.makedirs(build, exist_ok=True)
    if tools_only:
        with open(os.path.join(build, "build-tools.log"), "w", encoding="utf-8") as log:
            print("\nDone: %s" % os.path.relpath(build_tools(cfg, version, repo, head, log), ROOT))
        return 0
    vanillas = [check_vanilla(p, d) for p, d in zip(vanilla_paths, discs)]
    # Only a disc with a widescreen patch needs its executable, to check the
    # patch against the bytes each edition changes.
    vanilla_exes = [executable(p, repo) if d["widescreen"] else None
                    for p, d in zip(vanilla_paths, discs)]
    manifest_py = os.path.join(repo, "SRC", "manifest.py")
    if not os.path.isfile(manifest_py):
        fail("LMAST-Reverse at the pinned commit has no SRC/manifest.py (release manifests)")
    # Each write's switch and the changes report came with LMAST-Reverse 0808c3c.
    with open(manifest_py, encoding="utf-8") as f:
        if 'cmd == "changes"' not in f.read():
            fail("LMAST-Reverse at the pinned commit has no `manifest.py changes` "
                 "(each write's switch); pin 0808c3c or later")
    # What manifest.py records and checks: the disc, and the pinned commit (not with
    # --allow-dirty, which builds from tools manifest.py marks as uncommitted).
    sources = [{"sha1": v["sha1"], "redump": d["redump"].rstrip("/").rsplit("/", 1)[-1],
                "commit": None if "--allow-dirty" in flags else head}
               for d, v in zip(discs, vanillas)]

    out_dir = os.path.join(ROOT, "dist", "%s-%s" % (PROJECT, version))
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)

    start = time.time()
    with open(os.path.join(build, "build.log"), "w", encoding="utf-8") as log:
        log.write("LMASTER Mod %s from LMAST-Reverse %s%s\n\n"
                  % (version, head, ", LMAST-Realism %s" % realism if realism else ""))
        results = [build_edition(ed, disc, version, path, exe, repo, build,
                                 disc_folder(out_dir, disc), "--keep-isos" in flags, log, source)
                   for disc, path, exe, source in zip(discs, vanilla_paths, vanilla_exes, sources)
                   for ed in cfg["edition"]]
        tools_zip = build_tools(cfg, version, repo, head, log)
    for name in PLAYER_DOCS:
        shutil.copy2(os.path.join(ROOT, name), out_dir)
    write_hashes(os.path.join(out_dir, "HASHES.txt"), version, vanillas, results, head, realism,
                 cfg)
    write_sha256sums(out_dir)
    zpath = zip_folder(out_dir)
    print("\nDone in %.0f min: %s and %s" % ((time.time() - start) / 60,
                                              os.path.relpath(zpath, ROOT),
                                              os.path.relpath(tools_zip, ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
