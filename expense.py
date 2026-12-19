#!/usr/bin/env python3
"""A tiny command-line expense tracker. Data is saved in expenses.json next to the script.

Usage:
    python expense.py add 250 food "Lunch"
    python expense.py list
    python expense.py summary
    python expense.py delete 2
"""
import argparse
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.json")


def load(path=DATA_FILE):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return []


def save(expenses, path=DATA_FILE):
    path.write_text(json.dumps(expenses, indent=2, ensure_ascii=False), encoding="utf-8")


def add_expense(expenses, amount, category, note=""):
    next_id = max((e["id"] for e in expenses), default=0) + 1
    expense = {"id": next_id, "date": date.today().isoformat(), "amount": amount, "category": category.lower(), "note": note}
    expenses.append(expense)
    return expense


def summarise(expenses):
    """Return ({category: total}, grand_total)."""
    totals = defaultdict(float)
    for e in expenses:
        totals[e["category"]] += e["amount"]
    return dict(totals), sum(totals.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p_add = sub.add_parser("add")
    p_add.add_argument("amount", type=float)
    p_add.add_argument("category")
    p_add.add_argument("note", nargs="?", default="")
    sub.add_parser("list")
    sub.add_parser("summary")
    p_del = sub.add_parser("delete")
    p_del.add_argument("id", type=int)
    args = parser.parse_args()

    expenses = load()
    if args.command == "add":
        e = add_expense(expenses, args.amount, args.category, args.note)
        save(expenses)
        print(f"Added #{e['id']}: {e['amount']:.2f} {e['category']}")
    elif args.command == "list":
        for e in expenses:
            print(f"#{e['id']:<3} {e['date']}  {e['amount']:>9.2f}  {e['category']:<12} {e['note']}")
        if not expenses:
            print("No expenses yet.")
    elif args.command == "summary":
        totals, grand = summarise(expenses)
        for category, total in sorted(totals.items(), key=lambda kv: -kv[1]):
            print(f"{category:<14}{total:>10.2f}")
        print(f"{'TOTAL':<14}{grand:>10.2f}")
    else:
        remaining = [e for e in expenses if e["id"] != args.id]
        if len(remaining) == len(expenses):
            raise SystemExit(f"No expense with id {args.id}")
        save(remaining)
        print(f"Deleted #{args.id}")


if __name__ == "__main__":
    main()
