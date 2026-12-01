"""Check regional maps against the contribution template without fetching links."""

import argparse
from dataclasses import dataclass
from datetime import date
from pathlib import Path
import re


REGIONS = Path(__file__).resolve().parents[1] / "research" / "regions"
LAYERS = (
    "1. Grants and fiscal sponsors",
    "2. Municipal and emergency programs",
    "3. Recovery and mitigation",
    "4. Community groups",
)
HEADERS = ("Region", "Mapped by", "Research date", "Rules used")
ISO_DATE = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
READ_DATE = re.compile(
    rf"\b(?:date read\s*:?|read\s*:?)\s+({ISO_DATE})(?![\w-])"
    rf"|\b({ISO_DATE})\s*\(date read\)", re.IGNORECASE
)
BANNER = re.compile(r"^\s*>\s*\*\*Public organizations, not partners\.\*\*")
HEADING = re.compile(r"^ {0,3}##[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
DARK = re.compile(r"\*\*DARK\*\*")
LINK = re.compile(r"(?<![\w/])https?://[a-z0-9\[][^\s<>/|`\])]*(?:[^\s<>|`\])]*)", re.IGNORECASE)
FILENAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+){2,}\.md")
PLACEHOLDER = re.compile(
    r"<(?:URL|YYYY-MM-DD|Country|[A-Za-z]+[ \t][^<>\n=/]+)>|"
    r"\b(?:read|date read)\s*:?\s+YYYY-MM-DD\b", re.IGNORECASE
)
EMAIL = re.compile(r"[\w.!#$%&'*+/=?^`{|}~-]+@[\w-]+(?:\.[\w-]+)+")
PHONE = re.compile(
    r"(?<![\w$])(?:\+?\d{1,3}[ .-]?)?(?:\(\d{2,5}\)[ .-]?|"
    r"\d{2,5}[ .-])?\d{2,5}[ .-]\d{2,5}(?!\w)"
    r"|(?<![\w$])\+?\d{7,15}(?!\w)"
)


@dataclass(frozen=True, order=True)
class Problem:
    line: int
    code: str
    message: str
    warning: bool = False


def table_cells(line):
    """Split Markdown table cells, preserving escaped pipes."""
    line = line.strip().removeprefix("|")
    if line.endswith("|") and not line.endswith(r"\|"):
        line = line[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line)]


def check_layer(lines, heading_line):
    problems = []
    has_rows = False
    source_column = None
    delimiter_index = None
    for index, line in enumerate(lines):
        if "|" not in line:
            source_column = None
            continue
        cells = table_cells(line)
        if source_column is None:
            if index + 1 < len(lines) and "|" in lines[index + 1]:
                delimiter = table_cells(lines[index + 1])
                if len(cells) == len(delimiter) and all(
                    re.fullmatch(r":?-+:?", cell) for cell in delimiter
                ):
                    delimiter_index = index + 1
                    source_column = next(
                        (i for i, cell in enumerate(cells) if cell.lower() == "source"),
                        -1,
                    )
            continue
        if index == delimiter_index or not any(cells):
            continue
        has_rows = True
        if source_column < 0 or source_column >= len(cells) or not LINK.search(
            cells[source_column]
        ):
            problems.append(Problem(
                heading_line + index + 1, "unsourced-row",
                "Add an HTTP or HTTPS link in the Source column.",
            ))

    if not has_rows and not any(DARK.search(line) for line in lines):
        problems.append(Problem(
            heading_line, "unsourced-row", "Mark the empty layer **DARK** and give a reason.",
        ))
    return problems


def check_map(path, content, today):
    lines = content.splitlines()
    problems = []
    if not FILENAME.fullmatch(path.name):
        problems.append(Problem(
            1, "filename", "Use a lowercase country-state-or-province-region.md name.",
        ))
    if not any(BANNER.search(line) for line in lines):
        problems.append(Problem(1, "missing-banner", "Include the template banner."))

    try:
        cutoff = today.replace(year=today.year - 2)
    except ValueError:  # February 29 falls back to the last day of February.
        cutoff = today.replace(year=today.year - 2, day=28)

    def check_date(value, number, research=False):
        try:
            parsed = date.fromisoformat(value)
        except ValueError:
            if research:
                problems.append(Problem(
                    number, "missing-header", "Use a valid YYYY-MM-DD research date.",
                ))
            return
        if research and parsed > today:
            problems.append(Problem(number, "missing-header", "Research date is in the future."))
        elif parsed < cutoff:
            label = "Research date" if research else "Source read date"
            problems.append(Problem(number, "stale-source", f"{label} is older than 24 months.", True))

    for label in HEADERS:
        pattern = re.compile(rf"^\s*(?:\*\*{label}:\*\*|{label}:)\s*(.*)$")
        for number, line in enumerate(lines, 1):
            header = pattern.match(line)
            if not header:
                continue
            value = header[1].strip()
            if label == "Research date":
                match = re.fullmatch(rf"({ISO_DATE})(?:\s+\([^)]*\))?", value)
                check_date(match[1] if match else "", number, research=True)
            elif not value:
                problems.append(Problem(number, "missing-header", f"Fill in {label}."))
            break
        else:
            problems.append(Problem(1, "missing-header", f"Add the {label} header."))

    sections = []
    for number, line in enumerate(lines, 1):
        heading = HEADING.match(line)
        if heading:
            sections.append((heading[1], number))
        if PLACEHOLDER.search(line):
            problems.append(Problem(number, "template-leftover", "Replace the template placeholder."))
        without_dates = re.sub(
            rf"\b(?:{ISO_DATE}|\d{{4}}\.\d{{2}}\.\d{{2}}|\d{{2}}\.\d{{2}}\.\d{{4}})\b",
            " ", line,
        )
        if EMAIL.search(line) or any(
            7 <= sum(char.isdigit() for char in match[0]) <= 15
            for match in PHONE.finditer(without_dates)
        ):
            problems.append(Problem(
                number, "private-contact", "Use a link to a public organization contact page.",
            ))
        for match in READ_DATE.finditer(line):
            check_date(match[1] or match[2], number)

    found = {title for title, _ in sections}
    for title in (*LAYERS, "Summary", "Sources"):
        if title not in found:
            problems.append(Problem(1, "missing-section", f"Add the {title} section."))
    for index, (title, number) in enumerate(sections):
        if title in LAYERS:
            end = sections[index + 1][1] - 1 if index + 1 < len(sections) else len(lines)
            problems.extend(check_layer(lines[number:end], number))
    return sorted(problems)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args(argv)
    regions = Path("research/regions") if Path.cwd() == REGIONS.parents[1] else REGIONS
    paths = args.paths or [
        path for path in sorted(regions.iterdir())
        if path.is_file() and path.name != "TEMPLATE.md"
    ]
    failed = False
    today = date.today()
    for path in paths:
        try:
            problems = check_map(path, path.read_text(encoding="utf-8"), today)
        except (OSError, UnicodeError):
            problems = [Problem(1, "DARK", "Could not read this map as UTF-8.")]
        for problem in problems:
            code = f"warn: {problem.code}" if problem.warning else problem.code
            print(f"{path}:{problem.line}: {code}: {problem.message}")
            failed |= not problem.warning
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
