"""Interactive dashboard for the original student-generated simulation CSVs.

Run: python -m streamlit run dashboard.py
Validate against the student's Excel comparison: python dashboard.py --check
"""
import csv
import math
import sys
from pathlib import Path
from statistics import mean, median, quantiles

from liquidity_simulation import load_inputs, cash_path

ROOT = Path(__file__).resolve().parent
DATA = ROOT if (ROOT / "assumptions.csv").exists() else ROOT.parent / "case"
RESULTS = ROOT / "results"
EXISTING = 250000
STEP = 10000
SCENARIOS = {
    "Baseline": RESULTS / "baseline_n10000_seed42" / "simulation_paths.csv",
    "Payment delay": RESULTS / "stress_n10000_seed42" / "payment_delay.csv",
    "Unexpected expense": RESULTS / "stress_n10000_seed42" / "unexpected_expense.csv",
    "Capex deferral": RESULTS / "stress_n10000_seed42" / "capex_deferral.csv",
}
WEEKS = [f"cash_week_{w}" for w in range(14)]
DESCRIPTIONS = {
    "Baseline": "Historical payment delays sampled independently within customer segments.",
    "Payment delay": "One additional week of delay for every forecast invoice.",
    "Unexpected expense": "An additional DKK 250,000 payment in week 8.",
    "Capex deferral": "DKK 165,000 moved from week 6 to week 14. Still payable after the forecast.",
}


def load_scenario(path):
    credits, balances = [], []
    with path.open(encoding="utf-8-sig", newline="") as file:
        for i, row in enumerate(csv.DictReader(file), 1):
            cash = [int(row[w]) for w in WEEKS]
            credit = int(row["required_credit_dkk"])
            if (int(row["path_id"]) != i or min(cash) != int(row["minimum_cash_dkk"])
                or credit != max(0, -min(cash)) or cash[0] != 500000
                or int(row["receipts_dkk"]) + int(row["outstanding_after_horizon_dkk"]) != 6550000):
                raise ValueError(f"{path.name}: validation failed on row {i}")
            credits.append(credit)
            balances.append(cash)
    if len(credits) != 10000:
        raise ValueError(f"{path.name}: expected 10,000 paths")
    weekly = []
    for values in zip(*balances):
        cuts = quantiles(values, n=100, method="inclusive")
        weekly.append((cuts[4], median(values), cuts[94]))
    return {"credits": sorted(credits), "weekly": weekly}


def risk(credits, limit):
    return sum(c > limit for c in credits) / len(credits)


def minimum_limit(credits, tolerance):
    # tolerance is an integer percentage. Exact empirical exceedance criterion.
    allowed = len(credits) * tolerance // 100
    threshold = credits[len(credits) - allowed - 1]
    limit = ((threshold + STEP - 1) // STEP) * STEP
    assert sum(c > limit for c in credits) <= allowed
    assert limit == 0 or sum(c > limit - STEP for c in credits) > allowed
    return limit


def metrics(data, selected, tolerance):
    c = data["credits"]
    limit = minimum_limit(c, tolerance)
    return {
        "Cash shortage risk": risk(c, 0),
        "Risk after existing credit": risk(c, EXISTING),
        "Risk after selected credit": risk(c, selected),
        "Average required credit": mean(c),
        "Median required credit": median(c),
        "95th percentile required credit": quantiles(c, n=100, method="inclusive")[94],
        "Maximum required credit": max(c),
        "Recommended credit limit": limit,
        "Additional financing vs existing": max(0, limit - EXISTING),
        "Risk after recommended credit": risk(c, limit),
    }


def load_all():
    data = {name: load_scenario(path) for name, path in SCENARIOS.items()}
    assumptions, opening, invoices, pools, payments = load_inputs(DATA)
    if int(assumptions["existing_credit_limit"]) != EXISTING:
        raise ValueError("Unexpected existing credit limit")
    _, deterministic, _ = cash_path(opening, invoices, payments, [0] * len(invoices))
    return data, deterministic


def check():
    data, deterministic = load_all()
    # Benchmarks from the student's independently calculated Exercise 5.xlsx.
    expected = {
        "Baseline": (80.76, 10.87, 310000, 4.92),
        "Payment delay": (100.00, 99.98, 810000, 4.72),
        "Unexpected expense": (99.40, 54.39, 490000, 4.85),
        "Capex deferral": (55.23, 4.80, 250000, 4.80),
    }
    for name, case in data.items():
        m = metrics(case, EXISTING, 5)
        actual = (round(m["Cash shortage risk"] * 100, 2),
                  round(m["Risk after existing credit"] * 100, 2),
                  m["Recommended credit limit"],
                  round(m["Risk after recommended credit"] * 100, 2))
        if actual != expected[name]:
            raise ValueError(f"{name}: {actual} differs from Excel {expected[name]}")
        print(f"PASS: {name}: {actual}")
    if deterministic != [500000, 540000, 615000, 460000, 525000, 560000, 460000,
                         575000, 585000, 640000, 505000, 565000, 565000, 630000]:
        raise ValueError("Deterministic cash does not match the student's original forecast")
    print("PASS: Deterministic forecast matches all 14 Excel balances.")
    print("PASS: All 40,000 original simulation rows validated.")
    print("PASS: All four recommended limits meet the risk tolerance and are minimal.")


def app():
    import pandas as pd
    import plotly.graph_objects as go
    import streamlit as st

    st.set_page_config(page_title="Nordhavn Supply | Liquidity", layout="wide")
    st.title("Nordhavn Supply ApS")
    st.caption("13-week liquidity dashboard | Synthetic teaching case | 10,000 paired paths per scenario, seed 42")
    try:
        # Cache by file modification time, so replaced result files are reloaded.
        @st.cache_data
        def cached_load(file_versions):
            return load_all()
        versions = tuple(p.stat().st_mtime_ns for p in list(SCENARIOS.values()) +
                         [DATA / f for f in ("assumptions.csv", "forecast_invoices.csv",
                                             "historical_invoices.csv", "weekly_payments.csv")])
        data, deterministic = cached_load(versions)
    except (OSError, ValueError, KeyError) as exc:
        st.error(f"Cannot load original data: {exc}")
        st.stop()

    st.sidebar.header("Management decisions")
    name = st.sidebar.selectbox("Scenario", list(SCENARIOS))
    max_credit = max(max(s["credits"]) for s in data.values())
    slider_max = math.ceil(max_credit / 100000) * 100000
    selected = st.sidebar.slider("Available credit facility (DKK)", 0, slider_max, EXISTING, STEP)
    tolerance = st.sidebar.slider("Maximum acceptable liquidity risk (%)", 0, 20, 5, 1)
    st.sidebar.caption("Existing facility: DKK 250,000. Credit limits rounded up to DKK 10,000 increments.")
    st.subheader(name)
    st.write(DESCRIPTIONS[name])
    m = metrics(data[name], selected, tolerance)
    cols = st.columns(4)
    cols[0].metric("Cash shortage risk", f'{m["Cash shortage risk"]:.2%}')
    cols[1].metric("Risk after selected credit", f'{m["Risk after selected credit"]:.2%}')
    cols[2].metric("Recommended credit", f'DKK {m["Recommended credit limit"]:,.0f}')
    cols[3].metric("Additional vs existing", f'DKK {m["Additional financing vs existing"]:,.0f}')
    risk_selected = m["Risk after selected credit"]
    message = f"Selected facility: DKK {selected:,}. Estimated remaining risk: {risk_selected:.2%}. Target: at most {tolerance}%."
    if sum(c > selected for c in data[name]["credits"]) * 100 <= len(data[name]["credits"]) * tolerance:
        st.success(message + " Risk criterion met.")
    else:
        st.warning(message + " Risk criterion not met.")

    weeks = list(range(14))
    low, med, high = map(list, zip(*data[name]["weekly"]))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=weeks, y=low, name="5th percentile", line=dict(color="#60a5fa")))
    fig.add_trace(go.Scatter(x=weeks, y=high, name="95th percentile", fill="tonexty",
                             fillcolor="rgba(96,165,250,0.20)", line=dict(color="#60a5fa")))
    fig.add_trace(go.Scatter(x=weeks, y=med, name="Median", line=dict(color="#2563eb", width=3)))
    fig.add_trace(go.Scatter(x=weeks, y=deterministic, name="Original deterministic forecast",
                             line=dict(color="#16a34a", dash="dash")))
    fig.add_trace(go.Scatter(x=weeks, y=[-selected]*14, name="Selected credit threshold",
                             line=dict(color="#dc2626", dash="dash")))
    fig.add_trace(go.Scatter(x=weeks, y=[-EXISTING]*14, name="Existing credit threshold",
                             line=dict(color="#64748b", dash="dot")))
    fig.add_hline(y=0, line_color="gray", line_dash="dot")
    fig.update_layout(title="Weekly cash before financing", xaxis_title="Week",
                      yaxis_title="Cash balance (DKK)", hovermode="x unified",
                      legend=dict(orientation="h", y=-0.25), height=510)
    fig.update_xaxes(dtick=1)
    st.plotly_chart(fig, use_container_width=True)
    st.caption("The shaded region is the central 90% of cash balances at each week, not a simultaneous 90% band for entire paths. The deterministic line is the original baseline forecast, held fixed for comparison.")

    st.subheader("Compare all four scenarios")
    table = pd.DataFrame({n: metrics(d, selected, tolerance) for n, d in data.items()}).T
    risk_names = [c for c in table.columns if "risk" in c.lower()]
    money_names = [c for c in table.columns if c not in risk_names]
    st.dataframe(table.style.format({**{c: "{:.2%}" for c in risk_names},
                                    **{c: "{:,.0f}" for c in money_names}}),
                 use_container_width=True)
    comp = go.Figure(go.Bar(x=table.index.tolist(), y=table["Recommended credit limit"],
                           name="Recommended credit", marker_color="#2563eb"))
    comp.add_hline(y=EXISTING, line_dash="dash", annotation_text="Existing facility")
    comp.update_layout(title="Recommended credit by scenario", yaxis_title="DKK")
    comp.update_yaxes(rangemode="tozero")
    st.plotly_chart(comp, use_container_width=True)
    st.download_button("Download scenario comparison (CSV)", table.to_csv(index_label="Scenario"),
                       file_name="dashboard_comparison.csv", mime="text/csv")

    with st.expander("How to interpret the risk measures"):
        st.markdown("""
- **Cash shortage risk:** fraction of paths with negative cash at any week.
- **Risk after credit:** fraction with peak credit needs above the specified facility.
- **Required credit:** the deepest cash deficit in a path, or zero if none.
- **Average / median / 95th percentile / maximum:** typical and severe funding needs across paths.
- **Recommended credit:** smallest DKK 10,000 increment satisfying the chosen empirical risk tolerance.
- **Additional financing:** recommended credit less the existing facility, floored at zero.

The deterministic forecast assumes all payments arrive on time. Monte Carlo represents varying payment timing and the distribution of funding requirements. Stress tests are separate conditional scenarios, not assigned probabilities. The model omits defaults, correlated delays, customer concentration, seasonality, intrawweek shortages and financing costs. Capex deferral leaves a DKK 165,000 obligation in week 14. All data are synthetic; zero simulated risk is not a real-world guarantee.
""".replace("intrawweek", "intraweek"))


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        app()
