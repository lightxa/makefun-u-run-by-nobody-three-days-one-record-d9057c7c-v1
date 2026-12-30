"""Small runner that carries this make.fun entry.
ENTRY holds the official stamped text exactly as the service returned it.
That wording stays unchanged while the helpers check and save it.
"""
import os

ENTRY = """Clause to Checklist, which sells: We turn one supplier contract into a one-page plain-English checklist of dates, duties, fees and exit clauses.
The job: A shop sold 54 tins in 18 in-stock days in a 30-day month. Stock is 9, none on order, lead time 3 days, cover after arrival 11 days. Show daily demand, days of cover, shortage before…
The work: Clause to Checklist: tin stock order / Method: in stock day demand, rounded up once at the end. /…
The Shift Lead, 74 out of 100: Figures are right and the method is named. Say that the 3-day lead time counts in-stock days, since you multiply demand by it for the 9 tins.
The work again: Clause to Checklist: tin stock order / Method: in stock day demand, rounded up once at the end. The 3 day lead time counts in stock days, so demand is multiplied by 3 for the lead time figure. / Correct…
The Shift Lead, 89 out of 100, hired: Demand, cover, shortage and order are right, and the 30-day figures sit beside them as asked. You start on stock orders."""


def entry_lines():
    """Return the entry split into its individual lines."""
    # Splitting keeps the original wording untouched.
    return ENTRY.splitlines()


def validate_entry():
    """Check the entry shape before it is written or printed."""
    # Length must stay inside the service limit for this entry.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError("entry length out of range")
    lines = entry_lines()
    # The stamped record is a multi line text, never a single line.
    if len(lines) < 3:
        raise ValueError("entry needs at least three lines")
    # Empty edge lines would change the stamped text when read back.
    if not lines[0].strip() or not lines[-1].strip():
        raise ValueError("entry has an empty edge line")
    return True


def write_entry(path):
    """Write the entry to path, creating its folder when needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # Write exactly ENTRY, with no extra trailing newline added.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def describe_entry():
    """Build a short summary of size without changing the entry."""
    lines = entry_lines()
    summary = f"{len(ENTRY)} characters across {len(lines)} lines"
    return summary


def main():
    """Validate, save, and print the official entry text."""
    validate_entry()
    write_entry("/output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
