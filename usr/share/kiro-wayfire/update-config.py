#!/usr/bin/env python3
"""Bring changed Kiro defaults into the user's wayfire.ini and keep everything the user changed."""

# wayfire.ini has no include, so package updates can't reach a user's copy by themselves. Run at login by
# kiro-wayfire-session, before wayfire starts. Per option it compares three values:
#   base = what Kiro shipped when this file was last brought up to date (.kiro-shipped.ini; the first time, the
#          shipped version that looks most like the user's file),
#   user = what the file says now, new = what Kiro ships now.
# user == base: the option follows Kiro (changed, added or removed). Anything else is the user's and stays.
# Kiro's own scripts edit the file too: set-theme.sh (colours) and keyboard-from-installer.sh (layout, and the
# shortcuts on A/Q/Z/W/M for AZERTY). Those edits don't count as the user's.
# Any error leaves every file as it was: all is computed first, then written.

import datetime
import json
import os
import re
import shutil
import sys
from pathlib import Path

SHARE = Path(os.environ.get("KIRO_WAYFIRE_SHARE", "/usr/share/kiro-wayfire"))
GOLDEN = Path(os.environ.get("KIRO_WAYFIRE_GOLDEN", "/usr/share/kiro/kiro-wayfire/wayfire.ini"))
CONFIG = Path.home() / ".config"
INI = CONFIG / "wayfire.ini"
BASE = CONFIG / "wayfire/.kiro-shipped.ini"
RECORD = CONFIG / "wayfire/kirotux-appearance.ini"
ORIGINALS = CONFIG / "kirotux-wayfire-premium/originals.json"
KEEP_BACKUPS = 5
# Less than this share of the options in common with any shipped version: a config of the user's own.
MIN_COMMON = 0.6

SCRIPT_KEYS = {"active_color", "inactive_color", "background_color", "background", "xkb_layout", "xkb_variant"}
AZERTY = {"KEY_A": "KEY_Q", "KEY_Q": "KEY_A", "KEY_Z": "KEY_W", "KEY_W": "KEY_Z", "KEY_M": "KEY_SEMICOLON",
          "KEY_SEMICOLON": "KEY_M"}

_SECTION = re.compile(r"^\s*\[([^\]]+)\]\s*$")
_KEY = re.compile(r"^\s*([A-Za-z0-9_.-]+)\s*=(.*)$", re.DOTALL)


def _strip_comment(text):
    return re.split(r"(?<!\\)#", text, maxsplit=1)[0]


class Ini:
    """The options of a wayfire.ini with the lines they are on; the last one of a double option counts, as in wayfire."""

    def __init__(self, text):
        self.lines = text.splitlines(keepends=True)
        self.options = {}
        self.sections = {}
        section, i = None, 0
        while i < len(self.lines):
            line = self.lines[i]
            header = _SECTION.match(_strip_comment(line))
            if header:
                section = header.group(1).strip()
                self.sections[section] = i
            match = _KEY.match(line) if section and not header and not line.lstrip().startswith("#") else None
            if match:
                first, parts = i, [match.group(2)]
                while parts[-1].rstrip("\n").endswith("\\") and i + 1 < len(self.lines):
                    parts[-1] = parts[-1].rstrip("\n")[:-1]
                    i += 1
                    parts.append(self.lines[i])
                value = " ".join(" ".join(_strip_comment(p) for p in parts).split())
                self.options[(section, match.group(1))] = (value, first, i)
            i += 1

    def get(self, option):
        """Return the value of (section, key), None when it is not set."""
        return self.options[option][0] if option in self.options else None

    def raw(self, option):
        """Return the exact lines of (section, key)."""
        _value, first, last = self.options[option]
        return self.lines[first:last + 1]

    def comment_above(self, option):
        """Return the comment lines directly above (section, key)."""
        first = start = self.options[option][1]
        while start > 0 and self.lines[start - 1].lstrip().startswith("#"):
            start -= 1
        return self.lines[start:first]


def _azerty(value):
    return re.sub(r"KEY_[A-Z]+\b", lambda m: AZERTY.get(m.group(0), m.group(0)), value)


def _same(user, kiro):
    return user == kiro or (user is not None and kiro is not None and _azerty(user) == kiro)


def _chords(value):
    return {" ".join(sorted(part.split())) for part in (value or "").split("|") if "KEY_" in part or "BTN_" in part}


def original_values():
    """Return {(section, key): value} from before Kirotux Wayfire Premium changed the option (None = not set)."""
    if not ORIGINALS.is_file():
        return {}
    out = {}
    for name, raw in json.loads(ORIGINALS.read_text(encoding="utf-8")).items():
        section, key = name.rsplit("/", 1)
        out[(section, key)] = Ini(f"[{section}]\n{raw}").get((section, key)) if raw else None
    return out


def find_base(user, versions, before):
    """Return the shipped version the user's file comes from, None when it looks like none of them."""
    values = {option: user.get(option) for option in user.options} | before
    best, best_wrong = None, None
    for version in versions:
        options = [o for o in version.options.keys() | values.keys() if o[1] not in SCRIPT_KEYS]
        wrong = sum(not _same(values.get(o), version.get(o)) for o in options)
        if best is None or wrong <= best_wrong:
            best, best_wrong, total = version, wrong, len(options)
    return best if best and best_wrong <= total * (1 - MIN_COMMON) else None


def plan(user, base, new, owned):
    """Return {(section, key): new lines, None = remove} for the options that follow Kiro."""
    changes = {}
    # shortcuts the user made or moved: a new Kiro shortcut on the same keys would start two things
    taken = set()
    for option, (value, _first, _last) in user.options.items():
        if not _same(value, base.get(option)) and value != new.get(option):
            taken |= _chords(value)
    for option in base.options.keys() | new.options.keys():
        old, now, have = base.get(option), new.get(option), user.get(option)
        if old == now or have == now or option in owned or (option[1] in SCRIPT_KEYS and have is not None):
            continue
        if option == ("core", "plugins") and have != old and None not in (old, now, have):
            names = [p for p in have.split() if p in now.split() or p not in old.split()]
            names += [p for p in now.split() if p not in old.split() and p not in names]
            if names != have.split():
                changes[option] = [f"plugins = {' '.join(names)}\n"]
        elif _same(have, old):
            if now is not None and _chords(now) & taken:
                print(f"kept off, the keys are in use: {option[0]}/{option[1]}", file=sys.stderr)
                continue
            changes[option] = new.raw(option) if now is not None else None
    # a command without its shortcut (left out above) does nothing: leave it out too
    for section, key in list(changes):
        twin = (section, "binding_" + key.removeprefix("command_"))
        if key.startswith("command_") and user.get((section, key)) is None and twin in new.options \
                and user.get(twin) is None and twin not in changes:
            del changes[(section, key)]
    return changes


def merge(user, new, changes):
    """Return the text of the user's file with the changes in it."""
    lines = [[line] for line in user.lines]
    tail = []
    for option, raw in changes.items():
        if option in user.options:
            _value, first, last = user.options[option]
            for i in range(first, last + 1):
                lines[i] = []
            if raw:
                lines[first] = [_ended(line) for line in raw]
    known = {line.strip() for line in user.lines}
    order = list(new.options)
    last_in = {}
    for section, key in order:
        option = (section, key)
        if option in user.options:
            last_in[section] = user.options[option][2]
        elif changes.get(option):
            comment = [line for line in new.comment_above(option) if line.strip() not in known]
            block = [_ended(line) for line in comment + changes[option]]
            if section in last_in or section in user.sections:
                lines[last_in.setdefault(section, user.sections.get(section))] += block
            else:
                if f"[{section}]\n" not in tail:
                    tail += ["\n", f"[{section}]\n"]
                tail += block
    if lines and lines[-1]:
        lines[-1][-1] = _ended(lines[-1][-1])
    return "".join("".join(line) for line in lines) + "".join(tail)


def _ended(line):
    return line if line.endswith("\n") else line + "\n"


def premium_originals(base, new, owned):
    """Return the updated originals.json of Kirotux Wayfire Premium (what its Reset puts back), None when unchanged."""
    if not owned or not ORIGINALS.is_file():
        return None
    originals = json.loads(ORIGINALS.read_text(encoding="utf-8"))
    changed = False
    for section, key in owned:
        name, option = f"{section}/{key}", (section, key)
        if name not in originals or base.get(option) == new.get(option):
            continue
        raw = originals[name]
        value = Ini(f"[{section}]\n{raw}").get(option) if raw else None
        if _same(value, base.get(option)):
            originals[name] = "".join(new.raw(option)) if option in new.options else None
            changed = True
    return json.dumps(originals, indent=2, sort_keys=True) + "\n" if changed else None


def write(path, text):
    """Replace path in one step, with the permissions it had."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".kiro-new")
    temp.write_text(text, encoding="utf-8")
    if path.exists():
        shutil.copymode(path, temp)
    os.replace(temp, path)


def main():
    """Bring wayfire.ini up to date; a link or a config of the user's own is left alone."""
    if INI.is_symlink() or not INI.is_file():
        return 0
    golden = GOLDEN.read_text(encoding="utf-8")
    if BASE.is_file() and BASE.read_text(encoding="utf-8") == golden:
        return 0
    user, new = Ini(INI.read_text(encoding="utf-8")), Ini(golden)
    if BASE.is_file():
        base = Ini(BASE.read_text(encoding="utf-8"))
    else:
        shipped = [Ini(p.read_text(encoding="utf-8")) for p in sorted((SHARE / "shipped").glob("*.ini"))]
        base = find_base(user, shipped, original_values())
    if base is None:
        print("wayfire.ini is the user's own config: left alone", file=sys.stderr)
        return 0
    owned = set(Ini(RECORD.read_text(encoding="utf-8")).options) if RECORD.is_file() else set()
    changes = plan(user, base, new, owned)
    originals = premium_originals(base, new, owned)
    text = merge(user, new, changes) if changes else None

    if text is not None:
        result = Ini(text)
        for option in user.options.keys() | changes.keys():
            wanted = user.get(option)
            if option in changes:
                raw = changes[option]
                wanted = Ini(f"[{option[0]}]\n" + "".join(raw)).get(option) if raw else None
            if result.get(option) != wanted:
                raise ValueError(f"{option}: {result.get(option)!r} instead of {wanted!r}")
        folder = BASE.parent
        folder.mkdir(parents=True, exist_ok=True)
        shutil.copy2(INI, folder / f".kiro-before-update-{datetime.datetime.now():%Y%m%d-%H%M%S}.ini")
        for old in sorted(folder.glob(".kiro-before-update-*.ini"))[:-KEEP_BACKUPS]:
            old.unlink()
        write(INI, text)
        print(f"wayfire.ini: {len(changes)} Kiro defaults updated", file=sys.stderr)
    if originals is not None:
        write(ORIGINALS, originals)
    write(BASE, golden)
    return 0


if __name__ == "__main__":
    sys.exit(main())
