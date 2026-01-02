#!/usr/bin/env python3
"""Output current and next quarter info in shell-friendly format."""

from datetime import date


def quarter_for_month(month: int) -> int:
    return ((month - 1) // 3) + 1


def main() -> None:
    today = date.today()
    current_q = quarter_for_month(today.month)
    current = f"Q{current_q} {today.year}"

    # Add 3 months to get next quarter (simple month math)
    next_month = today.month + 3
    next_year = today.year
    if next_month > 12:
        next_month -= 12
        next_year += 1

    next_q = quarter_for_month(next_month)
    next_val = f"Q{next_q} {next_year}"

    print(f"CURRENT_Q=\"{current}\"")
    print(f"NEXT_Q=\"{next_val}\"")


if __name__ == "__main__":
    main()
