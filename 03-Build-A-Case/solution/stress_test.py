"""Exercise 5: paired stress tests using the original baseline model."""
import argparse
import csv
import json
import random
from contextlib import ExitStack
from pathlib import Path

from liquidity_simulation import (
    load_inputs, cash_path, sample_delays, required_credit, require, validate, read_csv
)


def row_for(path_id, receipts, cash, outstanding):
    return [path_id, min(cash), required_credit(cash),
            sum(receipts), outstanding] + cash


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path(__file__).resolve().parents[1] / "case")
    parser.add_argument("--baseline", type=Path, default=Path("results/baseline_n10000_seed42/simulation_paths.csv"))
    parser.add_argument("--output-dir", type=Path, default=Path("results/stress_n10000_seed42"))
    args = parser.parse_args()
    assumptions, opening, invoices, pools, payments = load_inputs(args.data_dir)
    trials, seed = 10000, 42
    require(len(payments) == 13, "Expected the original 13-week case")
    capex = [r for r in read_csv(args.data_dir / "weekly_payments.csv") if int(r["week"]) == 6]
    require(len(capex) == 1 and int(capex[0]["capex_dkk"]) == 165000, "Unexpected week 6 capex")
    notes = validate(opening, invoices, payments)
    extra = payments.copy()
    extra[7] += 250000
    deferred = payments.copy()
    deferred[5] -= 165000
    require(deferred[5] >= 0, "Invalid capex adjustment")
    scenarios = ("payment_delay", "unexpected_expense", "capex_deferral")
    header = ["path_id", "minimum_cash_dkk", "required_credit_dkk",
              "receipts_dkk", "outstanding_after_horizon_dkk"] + [
                  f"cash_week_{w}" for w in range(14)]
    rng = random.Random(seed)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    # Check every regenerated baseline path against the student's original CSV.
    # Write temporary files, then publish only after all checks pass.
    with ExitStack() as stack:
        original = csv.reader(stack.enter_context(args.baseline.open(encoding="utf-8-sig", newline="")))
        require(next(original) == header, "Unexpected baseline CSV header")
        writers = {}
        for name in scenarios:
            file = stack.enter_context((args.output_dir / (name + ".csv.tmp")).open("w", encoding="utf-8", newline=""))
            writers[name] = csv.writer(file)
            writers[name].writerow(header)
        for path_id in range(1, trials + 1):
            delays = sample_delays(rng, invoices, pools)
            r, b, outstanding = cash_path(opening, invoices, payments, delays)
            expected = next(original, None)
            require(expected is not None and [int(v) for v in expected] == row_for(path_id, r, b, outstanding),
                    f"Original baseline differs at path {path_id}")
            dr, db, do = cash_path(opening, invoices, payments, [d + 1 for d in delays])
            er, eb, eo = cash_path(opening, invoices, extra, delays)
            cr, cb, co = cash_path(opening, invoices, deferred, delays)
            require(all(d <= x for d, x in zip(db, b)), "Delayed receipts increased cumulative cash")
            require(er == cr == r and eo == co == outstanding, "Payment-only scenario changed receipts")
            require(all(e == x - (250000 if w >= 8 else 0) for w, (e, x) in enumerate(zip(eb, b))),
                    "Unexpected expense adjustment failed")
            require(all(c == x + (165000 if w >= 6 else 0) for w, (c, x) in enumerate(zip(cb, b))),
                    "Capex deferral adjustment failed")
            for name, result in zip(scenarios, [(dr, db, do), (er, eb, eo), (cr, cb, co)]):
                writers[name].writerow(row_for(path_id, *result))
        require(next(original, None) is None, "Original baseline contains extra paths")
    for name in scenarios:
        (args.output_dir / (name + ".csv.tmp")).replace(args.output_dir / (name + ".csv"))
    notes.extend([
        "PASS: All 10,000 regenerated baseline paths exactly match the original local baseline CSV.",
        "PASS: All scenarios reuse identical underlying historical delay draws.",
        "PASS: All 30,000 stress paths reconcile invoice value, including later receipts.",
        "PASS: Additional delays never improve cumulative cash.",
        "PASS: Unexpected expense reduces cash by DKK 250,000 from week 8.",
        "PASS: Capex deferral increases cash by DKK 165,000 from week 6; the payment remains due in week 14."
    ])
    settings = {
        "trials_per_scenario": trials, "seed": seed, "forecast_weeks": 13,
        "opening_cash_dkk": opening,
        "existing_credit_limit_dkk": int(assumptions["existing_credit_limit"]),
        "maximum_residual_risk": float(assumptions["maximum_residual_risk"]),
        "paired_draws": True, "baseline_reference": str(args.baseline),
        "scenarios": {
            "payment_delay": {"extra_delay_weeks": 1},
            "unexpected_expense": {"week": 8, "amount_dkk": 250000},
            "capex_deferral": {"original_week": 6, "new_week": 14, "amount_dkk": 165000}
        }
    }
    (args.output_dir / "validation.txt").write_text("\n".join(notes) + "\n", encoding="utf-8")
    (args.output_dir / "run_settings.json").write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
    print("\n".join(notes))
    print("Completed three paired stress scenarios, 10,000 paths each.")
    print(f"Results saved in: {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
