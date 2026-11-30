"""Monte Carlo liquidity case: validation and baseline simulation (standard library)."""
import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def load_inputs(data_dir):
    assumptions = {
        row["parameter"]: row["value"]
        for row in read_csv(data_dir / "assumptions.csv")
    }
    opening = int(assumptions["opening_cash"])
    horizon = int(assumptions["forecast_weeks"])
    history = read_csv(data_dir / "historical_invoices.csv")
    forecast = read_csv(data_dir / "forecast_invoices.csv")
    payments = read_csv(data_dir / "weekly_payments.csv")
    for label, rows in [("historical", history), ("forecast", forecast)]:
        ids = [row["invoice_id"] for row in rows]
        require(all(ids) and len(ids) == len(set(ids)), f"Invalid {label} IDs")
        require(all(int(row["amount_dkk"]) > 0 for row in rows),
                f"Invalid {label} amount")
    pools = defaultdict(list)
    for row in history:
        due, paid = int(row["due_week"]), int(row["paid_week"])
        require(due < 0 and paid <= 0 and 0 <= paid - due <= 4,
                "Invalid historical payment weeks")
        pools[row["customer_segment"]].append(paid - due)
    invoices = []
    for row in forecast:
        segment = row["customer_segment"]
        due = int(row["due_week"])
        require(segment in pools and 1 <= due <= horizon, "Invalid forecast invoice")
        invoices.append((segment, int(row["amount_dkk"]), due))
    by_week = {}
    fields = ("supplier_dkk", "payroll_dkk", "overhead_dkk", "tax_dkk", "capex_dkk")
    for row in payments:
        week = int(row["week"])
        amounts = [int(row[field]) for field in fields]
        require(week not in by_week and min(amounts) >= 0, "Invalid weekly payments")
        by_week[week] = sum(amounts)
    require(set(by_week) == set(range(1, horizon + 1)), "Missing or extra payment week")
    return assumptions, opening, invoices, pools, [by_week[w] for w in range(1, horizon + 1)]


def cash_path(opening, invoices, payments, delays):
    """Return weekly receipts, cash incl. week zero, and receipts beyond horizon."""
    horizon = len(payments)
    receipts = [0] * horizon
    later = 0
    require(len(invoices) == len(delays), "Delay count mismatch")
    for (_, amount, due), delay in zip(invoices, delays):
        week = due + delay
        require(week >= 1, "Invalid simulated receipt week")
        if week <= horizon:
            receipts[week - 1] += amount
        else:
            later += amount
    require(sum(receipts) + later == sum(i[1] for i in invoices),
            "Invoice reconciliation failed")
    balances = [opening]
    for receipt, payment in zip(receipts, payments):
        balances.append(balances[-1] + receipt - payment)
    return receipts, balances, later


def required_credit(balances):
    return max(0, -min(balances))


def validate(opening, invoices, payments):
    notes = []
    example = [("Example", 100_000, 1)]
    r, b, later = cash_path(100_000, example, [80_000, 80_000], [1])
    outstanding_w1 = sum(i[1] for i in example) - r[0]
    require(b == [100_000, 20_000, 40_000], "Manual cash example failed")
    require(required_credit(b) == 0 and outstanding_w1 == 100_000 and later == 0,
            "Manual credit or receivable check failed")
    notes.append("PASS: Manual example: W1 cash 20,000; W2 cash 40,000; "
                 "required credit 0; W1 outstanding 100,000 DKK.")
    # An additional test places the same invoice beyond the two-week horizon.
    r, b, later = cash_path(100_000, example, [80_000, 80_000], [2])
    require(r == [0, 0] and later == 100_000 and required_credit(b) == 60_000,
            "Beyond-horizon example failed")
    notes.append("PASS: Beyond-horizon invoice retained; credit requirement 60,000 DKK.")
    r, b, later = cash_path(opening, invoices, payments, [0] * len(invoices))
    # Benchmark transcribed from the student's independently built Excel forecast.
    excel = [500000, 540000, 615000, 460000, 525000, 560000, 460000,
             575000, 585000, 640000, 505000, 565000, 565000, 630000]
    require(b == excel and later == 0 and required_credit(b) == 0,
            "Zero-delay forecast differs from Excel benchmark")
    notes.append("PASS: All 13 zero-delay closing balances match the Excel benchmark.")
    return notes


def sample_delays(rng, invoices, pools):
    # Every historical invoice has equal sampling weight within its segment.
    return [rng.choice(pools[segment]) for segment, _, _ in invoices]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_data = Path(__file__).resolve().parents[1] / "case"
    parser.add_argument("--data-dir", type=Path, default=default_data)
    parser.add_argument("--trials", type=int)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    assumptions, opening, invoices, pools, payments = load_inputs(args.data_dir)
    trials = args.trials if args.trials is not None else int(assumptions["simulation_count"])
    seed = args.seed if args.seed is not None else int(assumptions["random_seed"])
    require(trials > 0, "Trials must be positive")
    notes = validate(opening, invoices, payments)
    for line in notes:
        print(line)
    if args.validate_only:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        (args.output_dir / "validation.txt").write_text("\n".join(notes) + "\n", encoding="utf-8")
        print("Validation complete. No stochastic simulations run.")
        return

    rng = random.Random(seed)
    out = args.output_dir / f"baseline_n{trials}_seed{seed}"
    out.mkdir(parents=True, exist_ok=True)
    total_value = sum(i[1] for i in invoices)
    with (out / "simulation_paths.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["path_id", "minimum_cash_dkk", "required_credit_dkk",
                         "receipts_dkk", "outstanding_after_horizon_dkk"]
                        + [f"cash_week_{w}" for w in range(len(payments) + 1)])
        for path_id in range(1, trials + 1):
            delays = sample_delays(rng, invoices, pools)
            receipts, cash, outstanding = cash_path(opening, invoices, payments, delays)
            writer.writerow([path_id, min(cash), required_credit(cash),
                             sum(receipts), outstanding] + cash)
    notes.append(f"PASS: All {trials:,} simulated paths reconcile to DKK {total_value:,}.")
    (out / "validation.txt").write_text("\n".join(notes) + "\n", encoding="utf-8")
    (out / "run_settings.json").write_text(json.dumps({
        "scenario": "baseline", "trials": trials, "seed": seed,
        "forecast_weeks": len(payments), "opening_cash_dkk": opening,
        "existing_credit_limit_dkk": int(assumptions["existing_credit_limit"]),
        "maximum_residual_risk": float(assumptions["maximum_residual_risk"]),
        "sampling": "independent historical invoice delays with replacement within segment",
        "forecast_invoice_total_dkk": total_value
    }, indent=2) + "\n", encoding="utf-8")
    print(notes[-1])
    print(f"Completed {trials:,} simulations (seed {seed}).")
    print(f"Results saved in: {out.resolve()}")


if __name__ == "__main__":
    main()
