from datetime import date
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch

from scripts.check_region import check_map, main


TODAY = date(2026, 12, 1)
PATH = Path("us-or-example-county.md")
BANNER = "> **Public organizations, not partners.**"
ROW = "| Sample group | [Public source](https://example.org/groups) |"
VALID = f"""# Regional map

{BANNER}

**Region:** Example County
**Mapped by:** example-mapper
**Research date:** 2026-11-30
**Rules used:** Cite public sources and mark unconfirmed items **unverified**.

## Summary

A partial map with one sourced group.

## 1. Grants and fiscal sponsors

**DARK** because grant listings were unavailable.

## 2. Municipal and emergency programs

**DARK** because program listings were unavailable.

## 3. Recovery and mitigation

**DARK** because recovery listings were unavailable.

## 4. Community groups

### Groups with public listings

| Group | Source |
| --- | --- |
{ROW}
| | |

## Sources

1. https://example.org/groups (read 2026-11-30)
"""


class CheckMapTests(unittest.TestCase):
    def assert_problem(self, text, code, line, path=PATH):
        problems = check_map(path, text, TODAY)
        self.assertIn((code, line), [(problem.code, problem.line) for problem in problems])

    def test_valid_map(self):
        self.assertEqual(check_map(PATH, VALID, TODAY), [])

    def test_html_markup_and_dotted_date(self):
        text = VALID.replace("A partial map with one sourced group.",
                             'A partial map.<br /> Updated 2026.11.30.')
        text = text.replace(ROW, '| Group | <a href="https://example.org">Source</a> |')
        self.assertEqual(check_map(PATH, text, TODAY), [])

    def test_missing_banner(self):
        self.assert_problem(VALID.replace(BANNER, ""), "missing-banner", 1)

    def test_missing_headers(self):
        for label in ("Region", "Mapped by", "Research date", "Rules used"):
            with self.subTest(label=label):
                self.assert_problem(VALID.replace(f"**{label}:**", label), "missing-header", 1)

    def test_invalid_research_dates(self):
        for value in ("2026-1-01", "2026-02-30", "2026-12-02"):
            with self.subTest(value=value):
                self.assert_problem(VALID.replace("2026-11-30", value, 1), "missing-header", 7)

    def test_missing_sections(self):
        for line in VALID.splitlines():
            if line.startswith("## "):
                with self.subTest(section=line):
                    self.assert_problem(VALID.replace(line, ""), "missing-section", 1)

    def test_link_in_wrong_column(self):
        self.assert_problem(
            VALID.replace(ROW, "| https://example.org/group | **unverified** |"),
            "unsourced-row", VALID.splitlines().index(ROW) + 1,
        )

    def test_dash_only_body_row_has_content(self):
        self.assert_problem(
            VALID.replace(ROW, "| --- | --- |"),
            "unsourced-row", VALID.splitlines().index(ROW) + 1,
        )

    def test_empty_layer_requires_its_own_dark_mark(self):
        text = VALID.replace(ROW, "").replace("## Sources", "## Gaps\n\n**DARK**\n\n## Sources")
        self.assert_problem(
            text, "unsourced-row", VALID.splitlines().index("## 4. Community groups") + 1,
        )

    def test_template_placeholders(self):
        for value in ("<Region name>", "<your GitHub handle>", "<URL>"):
            with self.subTest(value=value):
                self.assert_problem(VALID.replace("Example County", value), "template-leftover", 5)

    def test_private_contact_formats(self):
        for value in (
            "sample@example.invalid", "mailto:sample@example.invalid",
            "(202) 555-0100", "+44 20 7946 0958", "202.555.0100", "2025550100",
        ):
            with self.subTest(value=value):
                text = VALID + value
                problems = check_map(PATH, text, TODAY)
                self.assertEqual(
                    [(p.code, p.line) for p in problems],
                    [("private-contact", len(text.splitlines()))],
                )
                self.assertNotIn(value, problems[0].message)

    def test_filename(self):
        for filename in ("US-or-county.md", "us-county.md", "us-or--county.md", "us-or-county.txt"):
            with self.subTest(filename=filename):
                self.assert_problem(VALID, "filename", 1, Path(filename))

    def test_stale_date_boundary_and_warning_level(self):
        boundary = VALID.replace("2026-11-30", "2024-12-01")
        self.assertEqual(check_map(PATH, boundary, TODAY), [])
        for text in (
            VALID.replace("2026-11-30", "2024-11-30"),
            VALID.replace("read 2026-11-30", "date read: 2024-11-30"),
        ):
            with self.subTest(text=text.splitlines()[-1]):
                problems = check_map(PATH, text, TODAY)
                self.assertTrue(problems)
                self.assertTrue(all(p.code == "stale-source" and p.warning for p in problems))

    def test_cli_status_and_precise_line(self):
        line = VALID.splitlines().index(ROW) + 1
        for text, status, expected in (
            (VALID, 0, ""),
            (VALID.replace(ROW, "| Group | |"), 1, f"{PATH}:{line}: unsourced-row:"),
            (VALID.replace("2026-11-30", "2020-01-01"), 0, f"{PATH}:7: warn: stale-source:"),
        ):
            with self.subTest(status=status, expected=expected):
                with patch.object(Path, "read_text", return_value=text), patch(
                    "sys.stdout", new_callable=StringIO
                ) as output:
                    self.assertEqual(main([str(PATH)]), status)
                if expected:
                    self.assertIn(expected, output.getvalue())
                else:
                    self.assertEqual(output.getvalue(), "")
