"""Introductory Monte Carlo exercise; illustrative DKK amounts only."""
import argparse
import random
from statistics import mean

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=100)
    parser.add_argument("--late-probability", type=float, default=0.20)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.trials < 1 or not 0 <= args.late_probability <= 1:
        parser.error("Trials must be positive and probability must be between 0 and 1.")

    opening_cash = 100_000
    invoice = 150_000
    payments = 200_000
    rng = random.Random(args.seed)
    balances = []
    for _ in range(args.trials):
        paid_this_week = rng.random() >= args.late_probability
        receipts = invoice if paid_this_week else 0
        balances.append(opening_cash + receipts - payments)

    shortages = sum(balance < 0 for balance in balances)
    print(f"Trials: {args.trials:,}")
    print(f"Assumed late-payment probability: {args.late_probability:.1%}")
    print(f"Seed: {args.seed}")
    print(f"Negative closing cash: {shortages:,} scenarios")
    print(f"Estimated shortage probability: {shortages / args.trials:.2%}")
    print(f"Average closing cash: DKK {mean(balances):,.2f}")

if __name__ == "__main__":
    main()
