from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "configs/booklets/01-data-and-the-physical-world-from-meaning-to-realization-en.conf"
TEMPLATE = ROOT / "booklets/templates/en/meta.tex"


class BookletMetadataTests(unittest.TestCase):
    def test_short_title_escapes_tex_ampersand_before_generation(self) -> None:
        config = CONFIG.read_text(encoding="utf-8")
        match = re.search(r'^BOOKLET_TITLE_SHORT="(.*)"$', config, re.MULTILINE)
        self.assertIsNotNone(match, "English booklet short-title metadata is missing")
        assert match is not None

        short_title = match.group(1)
        self.assertEqual(r"Data \& Physical World", short_title)
        self.assertIsNone(
            re.search(r"(?<!\\)&", short_title),
            "An ampersand in plain-text title metadata must be escaped for LaTeX.",
        )

        generated_meta = TEMPLATE.read_text(encoding="utf-8").replace(
            "@BOOKLET_TITLE_SHORT@", short_title
        )
        self.assertIn(
            r"\newcommand{\BookletTitleShort}{Data \& Physical World}",
            generated_meta,
        )


if __name__ == "__main__":
    unittest.main()
