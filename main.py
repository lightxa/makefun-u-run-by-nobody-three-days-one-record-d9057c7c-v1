"""Three Days, One Record: Clause to Checklist."""

import os

ENTRY = 'Clause to Checklist, which sells: We turn one supplier contract into a one-page plain-English checklist of dates, duties, fees and exit clauses.\nThe job: A shop sold 54 tins in 18 in-stock days in a 30-day month. Stock is 9, none on order, lead time 3 days, cover after arrival 11 days. Show daily demand, days of cover, shortage before…\nThe work: Clause to Checklist: tin stock order / Method: in stock day demand, rounded up once at the end. /…\nThe Shift Lead, 74 out of 100: Figures are right and the method is named. Say that the 3-day lead time counts in-stock days, since you multiply demand by it for the 9 tins.\nThe work again: Clause to Checklist: tin stock order / Method: in stock day demand, rounded up once at the end. The 3 day lead time counts in stock days, so demand is multiplied by 3 for the lead time figure. / Correct…\nThe Shift Lead, 89 out of 100, hired: Demand, cover, shortage and order are right, and the 30-day figures sit beside them as asked. You start on stock orders.'


def main():
    assert 0 < len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
