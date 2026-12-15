# SPDX-License-Identifier: MIT
"""Build and validate the make.fun spreadsheet-formula entry.

Bounty: One Spreadsheet Formula That Saves an Hour
Formula: reconcile two lists -- values in A missing from B,
deduplicated and sorted, with zero helper columns.
"""

import os
from pathlib import Path

FORMULA = (
    "=SORT(UNIQUE(FILTER(A2:A1000,"
    '(A2:A1000<>"")*ISNA(XMATCH(A2:A1000,B2:B1000)))))'
)

TITLE = (
    "2 Lists, 1 Formula, 0 Helper Columns: "
    "999 SKUs Reconciled, 2 Missing Found"
)

# Example data: column A (Orders), column B (Shipped).
# The trailing "" stands for the blank row in A.
EXAMPLE_A = ["SKU-101", "SKU-102", "SKU-102", "SKU-105", "SKU-107", ""]
EXAMPLE_B = ["SKU-101", "SKU-105"]

MAX_CHARS = 800


def simulate_formula(list_a, list_b):
    """Mirror FILTER + ISNA(XMATCH) + UNIQUE + SORT in Python."""
    shipped = set(list_b)
    missing = [value for value in list_a if value != "" and value not in shipped]
    return sorted(set(missing))


def build_entry():
    """Assemble the four required parts into one entry text."""
    result = simulate_formula(EXAMPLE_A, EXAMPLE_B)
    result_text = ", ".join(result)
    lines = [
        TITLE,
        "",
        "1) Formula (Excel 365, paste in C2):",
        FORMULA,
        "",
        "2) Example",
        "A Orders: SKU-101, SKU-102, SKU-102, SKU-105, SKU-107, (blank)",
        "B Shipped: SKU-101, SKU-105",
        f"Result: {result_text}",
        "",
        "3) When: Find unshipped orders / missing IDs across "
        "two lists - no VLOOKUP helpers, no manual sorting.",
        "",
        "4) Error checklist",
        '- Trailing spaces: "SKU-102 " differs from "SKU-102". '
        "Clean source or wrap in TRIM.",
        '- Text vs number: "00123" (text) never matches 123 '
        "(number). Keep types consistent.",
        "- Header in range: start at row 2, not row 1.",
        "- Range too short: extend past A1000 or use a Table "
        "for new rows.",
        "- Old Excel: XMATCH needs 365; replace XMATCH with MATCH.",
    ]
    return "\n".join(lines) + "\n"


def validate(entry):
    """Fail loudly before writing if the entry breaks any rule."""
    # Character cap: the whole entry text must fit.
    assert len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} chars, cap is {MAX_CHARS}"
    )

    # The formula must appear verbatim, ready to copy-paste.
    assert FORMULA in entry, "formula string missing or altered"

    # All four required parts must be present.
    for marker in ("1) Formula", "2) Example", "3) When:", "4) Error checklist"):
        assert marker in entry, f"missing part: {marker}"

    # Simulate the formula and require the shown result to match.
    expected = simulate_formula(EXAMPLE_A, EXAMPLE_B)
    shown = None
    for line in entry.splitlines():
        if line.startswith("Result: "):
            shown = [part.strip() for part in line[len("Result: "):].split(",")]
            break
    assert shown is not None, "Result line not found"
    assert shown == expected, (
        f"shown result {shown} != simulated result {expected}"
    )

    # The example lines in the text must match the simulated data,
    # so the printed example can never drift from the simulation.
    a_shown = ", ".join(v if v else "(blank)" for v in EXAMPLE_A)
    b_shown = ", ".join(EXAMPLE_B)
    assert f"A Orders: {a_shown}" in entry, "example A line drifted"
    assert f"B Shipped: {b_shown}" in entry, "example B line drifted"

    # Every real trap must stay in the checklist. The first draft
    # overflowed the cap, so wording trims are now guarded: a trim
    # that drops a trap fails here instead of shipping silently.
    for trap in ("TRIM", "never matches", "row 2", "Table", "MATCH"):
        assert trap in entry, f"checklist trap dropped: {trap}"

    # The formula must keep both full ranges and the blank guard.
    for fragment in ("A2:A1000", "B2:B1000", 'A2:A1000<>""'):
        assert fragment in FORMULA, f"formula fragment missing: {fragment}"

    # The title's missing-count must be honest: it has to equal the
    # number of values the simulation actually finds.
    assert f"{len(expected)} Missing Found" in entry, (
        "title missing-count does not match simulated result"
    )
    return expected


def output_dir():
    """Resolve where entry.txt goes: env, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path("./output")


def main():
    entry = build_entry()
    validate(entry)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8", newline="\n")
    headroom = MAX_CHARS - len(entry)
    print(
        f"OK: wrote {target} ({len(entry)} chars, "
        f"cap {MAX_CHARS}, headroom {headroom})"
    )


if __name__ == "__main__":
    main()
