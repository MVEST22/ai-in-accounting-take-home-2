"""Run: python metrics.py YYYY-MM monthly.csv [previous.csv]."""
import argparse
import csv
import json
from datetime import date, timedelta
from statistics import mean


def summarize(path, month):
    ratings = []
    seen = set()
    duplicates = 0
    with open(path, encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            if row["review_date_utc"][:7] != month:
                raise ValueError("Unexpected review month in " + path)
            key = tuple(sorted(row.items()))
            if key in seen:
                duplicates += 1
                continue
            seen.add(key)
            rating = float(row["rating"])
            if rating not in (1, 2, 3, 4, 5):
                raise ValueError("Invalid star rating")
            ratings.append(rating)
    if not ratings:
        raise ValueError("No reviews for " + month)
    low = sum(r <= 2 for r in ratings)
    return dict(month=month, reviews=len(ratings), duplicates_removed=duplicates,
                average_rating=mean(ratings), low_reviews=low,
                low_percent=100 * low / len(ratings))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("month")
    parser.add_argument("csv")
    parser.add_argument("previous_csv", nargs="?")
    args = parser.parse_args()
    current = summarize(args.csv, args.month)
    changes = None
    if args.previous_csv:
        prior_month = (date.fromisoformat(args.month + "-01") - timedelta(days=1)).strftime("%Y-%m")
        prior = summarize(args.previous_csv, prior_month)
        changes = {k: current[k] - prior[k] for k in ("reviews", "average_rating", "low_percent")}
    print(json.dumps(dict(current=current, changes=changes), indent=2))
