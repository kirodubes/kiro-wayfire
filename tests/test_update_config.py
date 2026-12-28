"""update-config.py: every wayfire.ini Kiro ever shipped ends up current, and what the user changed stays."""

import importlib.util
import json
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
FILE = "etc/skel/.config/wayfire.ini"
spec = importlib.util.spec_from_file_location("update_config", REPO / "usr/share/kiro-wayfire/update-config.py")
uc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(uc)


def _git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout


VERSIONS = [_git("show", f"{c}:{FILE}") for c in _git("log", "--reverse", "--format=%h", "--", FILE).split()]
NEW = (REPO / FILE).read_text(encoding="utf-8")
INSTALLER = re.compile(r"^# Live ISO only.*?calamares_polkit[^\n]*\n", re.MULTILINE | re.DOTALL)


def used(text, layout="us,be"):
    """Return text as Kiro's own scripts leave it on an installed system."""
    text = INSTALLER.sub("", text)
    text = re.sub(r"(?m)^(active_color|inactive_color|background_color|background) = .*", r"\1 = 0.1 0.2 0.3 1.0", text)
    text = re.sub(r"(?m)^xkb_layout = .*", f"xkb_layout = {layout}", text)
    if layout.startswith("be"):
        for old, new in (("close_top_view = <super> KEY_Q | <super> <shift> KEY_Q | <alt> KEY_F4",
                          "close_top_view = <super> KEY_A | <super> <shift> KEY_A | <alt> KEY_F4"),
                         ("toggle_always_on_top = <super> <shift> KEY_A", "toggle_always_on_top = <super> <shift> KEY_Q"),
                         ("binding_spotify = <super> <shift> KEY_M", "binding_spotify = <super> <shift> KEY_SEMICOLON")):
            text = text.replace(old + "\n", new + "\n")
    return text


class Home(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        config = self.root / ".config"
        (self.root / "shipped").mkdir()
        for i, text in enumerate(VERSIONS):
            (self.root / "shipped" / f"{i:03}.ini").write_text(text, encoding="utf-8")
        self.golden = self.root / "golden.ini"
        self.golden.write_text(NEW, encoding="utf-8")
        self.ini = config / "wayfire.ini"
        self.base = config / "wayfire/.kiro-shipped.ini"
        self.record = config / "wayfire/kirotux-appearance.ini"
        self.originals = config / "kirotux-wayfire-premium/originals.json"
        for path in (self.record, self.originals):
            path.parent.mkdir(parents=True)
        for name, value in {"SHARE": self.root, "GOLDEN": self.golden, "INI": self.ini, "BASE": self.base,
                            "RECORD": self.record, "ORIGINALS": self.originals}.items():
            patch = mock.patch.object(uc, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def run_on(self, text):
        self.ini.write_text(text, encoding="utf-8")
        self.assertEqual(uc.main(), 0)
        return uc.Ini(self.ini.read_text(encoding="utf-8"))

    def backups(self):
        return sorted(self.base.parent.glob(".kiro-before-update-*.ini"))


class EveryVersion(Home):
    def test_ends_up_current(self):
        want = uc.Ini(INSTALLER.sub("", NEW))
        for i, text in enumerate(VERSIONS):
            for layout in ("us,be", "be"):
                with self.subTest(version=i, layout=layout):
                    self.base.unlink(missing_ok=True)
                    before = uc.Ini(used(text, layout))
                    got = self.run_on(used(text, layout))
                    for option in want.options.keys() | got.options.keys():
                        if option[1] in uc.SCRIPT_KEYS and before.get(option) is not None:
                            self.assertEqual(got.get(option), before.get(option), option)
                        else:
                            self.assertTrue(uc._same(got.get(option), want.get(option)),
                                            f"{option}: {got.get(option)} / {want.get(option)}")

    def test_current_file_is_not_written(self):
        self.run_on(used(NEW))
        self.assertEqual(self.ini.read_text(encoding="utf-8"), used(NEW))
        self.assertEqual(self.backups(), [])


class UserEdits(Home):
    OLD = used(VERSIONS[-4])

    def test_changed_value_added_line_and_comment_stay(self):
        text = self.OLD.replace("command_terminal", "# my note\ncommand_terminal", 1)
        text = text.replace("[command]\n", "[command]\nbinding_mine = <super> <alt> KEY_F9\ncommand_mine = foo --bar\n", 1)
        text = re.sub(r"(?m)^border_size = .*", "border_size = 9", text)
        got = self.run_on(text)
        self.assertEqual(got.get(("decoration", "border_size")), "9")
        self.assertEqual(got.get(("command", "command_mine")), "foo --bar")
        self.assertIn("command_virtualmachines", self.ini.read_text(encoding="utf-8"))
        self.assertEqual(self.backups()[0].read_text(encoding="utf-8"), text)

    def test_removed_option_stays_removed(self):
        text = re.sub(r"(?m)^(binding|command)_spotify = .*\n", "", self.OLD)
        got = self.run_on(text)
        self.assertIsNone(got.get(("command", "command_spotify")))
        self.assertIsNotNone(got.get(("command", "command_virtualmachines")))

    def test_new_shortcut_never_takes_the_users_keys(self):
        text = self.OLD.replace("[command]\n", "[command]\nbinding_mine = <ctrl> <super> <shift> KEY_V\ncommand_mine = foo\n", 1)
        got = self.run_on(text)
        self.assertIsNone(got.get(("command", "binding_virtualmachines")))
        self.assertIsNone(got.get(("command", "command_virtualmachines")))

    def test_plugin_list_is_merged(self):
        old, new = "a = 1", "a = 1"
        base = uc.Ini(f"[core]\nplugins = one \\\n  two three\n{old}\n")
        golden = uc.Ini(f"[core]\nplugins = one three four\n{new}\n")
        user = uc.Ini("[core]\nplugins = one two three mine\na = 1\n")
        changes = uc.plan(user, base, golden, set())
        self.assertEqual(uc.Ini(uc.merge(user, golden, changes)).get(("core", "plugins")), "one three mine four")

    def test_removed_default_and_new_section(self):
        base, golden = uc.Ini("[a]\nx = 1\ny = 2\n"), uc.Ini("[a]\nx = 1\n\n[b]\n# why\nz = 3\n")
        user = uc.Ini("[a]\nx = 1\ny = 2")
        text = uc.merge(user, golden, uc.plan(user, base, golden, set()))
        self.assertEqual(text, "[a]\nx = 1\n\n[b]\n# why\nz = 3\n")

    def test_later_updates_use_the_stored_base(self):
        self.run_on(self.OLD)
        self.golden.write_text(NEW.replace("command_gaming = gaming-tweak-tool", "command_gaming = other"), encoding="utf-8")
        got = self.run_on(self.ini.read_text(encoding="utf-8"))
        self.assertEqual(got.get(("command", "command_gaming")), "other")


class LeftAlone(Home):
    def test_link(self):
        target = self.root / "dot.ini"
        target.write_text(used(VERSIONS[0]), encoding="utf-8")
        self.ini.symlink_to(target)
        self.assertEqual(uc.main(), 0)
        self.assertEqual(target.read_text(encoding="utf-8"), used(VERSIONS[0]))

    def test_own_config(self):
        text = "[core]\nplugins = move resize\nvwidth = 2\n\n[command]\nbinding_a = <super> KEY_T\ncommand_a = foot\n"
        self.run_on(text)
        self.assertEqual(self.ini.read_text(encoding="utf-8"), text)
        self.assertFalse(self.base.exists())

    def test_missing_file(self):
        self.assertEqual(uc.main(), 0)
        self.assertFalse(self.ini.exists())


class Premium(Home):
    def test_owned_option_stays_and_reset_gets_the_new_default(self):
        option = ("simple-tile", "tile_by_default")
        old = used(VERSIONS[-3])
        self.assertEqual(uc.Ini(old).get(option), "all")
        self.record.write_text("[simple-tile]\ntile_by_default = none\n", encoding="utf-8")
        self.originals.write_text(json.dumps({"simple-tile/tile_by_default": "tile_by_default = all\n",
                                              "decoration/border_size": "border_size = 9\n"}), encoding="utf-8")
        got = self.run_on(old.replace("tile_by_default = all", "tile_by_default = none"))
        self.assertEqual(got.get(option), "none")
        saved = json.loads(self.originals.read_text(encoding="utf-8"))
        self.assertEqual(saved["decoration/border_size"], "border_size = 9\n")
        self.assertIn("org.archlinux.logout", saved["simple-tile/tile_by_default"])


if __name__ == "__main__":
    unittest.main()
