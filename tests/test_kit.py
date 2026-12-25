"""The kit inside SKILL.md extracts and draws the example scene. Run: python3 -m unittest discover -s tests -v"""
import re
import shutil
import subprocess
import unittest
from pathlib import Path

TEXT = (Path(__file__).resolve().parent.parent / "SKILL.md").read_text(encoding="utf-8")


class KitTests(unittest.TestCase):
    def test_markers_appear_once(self):
        for marker in ("// KIT START", "// KIT END"):
            self.assertEqual(len(re.findall(rf"^{marker}$", TEXT, re.M)), 1, marker)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_example_scene_draws(self):
        kit = re.search(r"^// KIT START$.*?^// KIT END$", TEXT, re.M | re.S).group(0)
        scene = re.search(r"Example, a whole scene:\s+```js\n(.*?)```", TEXT, re.S).group(1)
        script = f"globalThis.document={{body:{{}}}};\n{kit}\n{scene}\nconsole.log(document.body.innerHTML)"
        run = subprocess.run(["node", "-"], input=script, capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(run.stdout.count("<svg"), 3)
        self.assertNotIn("NaN", run.stdout)


if __name__ == "__main__":
    unittest.main()
