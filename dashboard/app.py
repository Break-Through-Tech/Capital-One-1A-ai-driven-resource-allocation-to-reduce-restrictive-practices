"""CRDC Model Lab. Run: streamlit run dashboard/app.py."""

from pathlib import Path
import json
import sys

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from results import DATA, label, latest_experiments, load_snapshots, scores, year
import predict

st.set_page_config(page_title="Seclusion risk models · CRDC", layout="wide")
st.markdown(
    """<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600;8..60,700&family=Atkinson+Hyperlegible+Next:wght@400;500;600;700&display=swap');
:root {
  --desk:#E9EDF1; --sheet:#FFFFFF; --ink:#1B2430; --pencil:#66707C; --rule:#D3DAE2;
  --marker:#FFE45C;
  --display:"Source Serif 4", Georgia, serif; --body:"Atkinson Hyperlegible Next", -apple-system, sans-serif;
}
html, body, .stApp, button, input, textarea, [data-testid="stMarkdownContainer"] {font-family:var(--body);font-variant-numeric:tabular-nums}
.stApp {background:var(--desk);color:var(--ink)}
.block-container {max-width:1240px;padding-top:3rem;padding-bottom:4rem}
h1,h2,h3 {font-family:var(--display) !important;color:var(--ink);letter-spacing:-.01em}
h3 {font-size:26px !important;font-weight:600 !important}
h4 {font-family:var(--body) !important;font-size:16px !important;font-weight:700 !important;letter-spacing:0;
  color:var(--ink) !important;padding:0 0 6px !important}
[data-testid="stHeaderActionElements"] {display:none}
[data-testid="stCaptionContainer"], .stCaption {color:var(--pencil)}

/* Form labels and the status line */
[data-testid="stWidgetLabel"] p {font-size:13px !important;font-weight:600;color:var(--pencil)}
.status {font-size:13px;color:var(--pencil);margin:-4px 0 18px;line-height:1.6}
.status b {color:var(--ink);font-weight:500;background:var(--marker);padding:0 4px}
header[data-testid="stHeader"] {background:transparent}

/* Masthead */
.mast {display:flex;justify-content:space-between;align-items:baseline;gap:20px;flex-wrap:wrap;
  border-bottom:2px solid var(--ink);padding-bottom:10px;margin-bottom:26px}
.mast .mark {font-family:var(--display);font-weight:700;font-size:28px;color:var(--ink)}
.mast .by {font-size:13px;color:var(--pencil)}

/* The highlighter: the one accent on the page */
.hl {background-image:linear-gradient(100deg, rgba(255,228,92,0) 0%, rgba(255,228,92,.85) 2%, rgba(255,228,92,.7) 50%,
  rgba(255,228,92,.85) 97%, rgba(255,228,92,0) 100%);
  background-repeat:no-repeat;background-size:100% 62%;background-position:0 78%;
  padding:0 .12em;margin:0 -.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}

/* Finding */
.finding {background:var(--sheet);border-radius:6px;padding:34px 38px 30px;margin:6px 0 18px;
  box-shadow:0 1px 0 var(--rule), 0 8px 24px -18px rgba(27,36,48,.35)}
.finding .meta {font-size:13px;font-weight:600;color:var(--pencil);margin-bottom:14px}
.finding .claim {font-family:var(--display);font-weight:600;font-size:clamp(26px,3.3vw,40px);line-height:1.18;max-width:980px}
.finding .note {color:var(--pencil);font-size:15px;line-height:1.55;margin:16px 0 0;max-width:760px}

/* Figures: a ledger row, not cards */
[data-testid="stMetric"] {background:transparent;border-left:2px solid var(--ink);border-radius:0;padding:2px 0 4px 14px}
[data-testid="stMetricLabel"] p {font-size:13px;color:var(--pencil);font-weight:500}
[data-testid="stMetricValue"] {font-weight:600;color:var(--ink);font-size:30px}
[data-testid="stMetricDelta"] {font-size:12px}
[data-testid="stMetricDelta"] svg {display:none}
[data-testid="stMetricDelta"], [data-testid="stMetricDelta"] * {color:var(--pencil) !important;background:transparent !important}
[data-testid="stMetricDelta"] {padding:0 !important}

/* Sheets */
[class*="st-key-sheet"], [data-testid="stPlotlyChart"] {background:var(--sheet);border-radius:6px;padding:20px 22px;
  box-shadow:0 1px 0 var(--rule), 0 8px 24px -18px rgba(27,36,48,.35)}
[class*="st-key-sheet"] [data-testid="stPlotlyChart"] {box-shadow:none;padding:0}
[data-testid="stDataFrame"], [data-testid="stTable"] {background:var(--sheet);border-radius:6px;overflow:hidden;
  box-shadow:0 1px 0 var(--rule)}
[data-testid="stExpander"] details {background:var(--sheet);border:none;border-radius:6px;box-shadow:0 1px 0 var(--rule)}

/* Views: text tabs with an ink underline */
[class*="st-key-view_"] div[role="radiogroup"] {gap:26px;border-bottom:1px solid var(--rule);width:100%;padding:0;
  flex-wrap:nowrap !important;overflow-x:auto;scrollbar-width:none}
[class*="st-key-view_"] label {flex:none;margin:0 0 -1px !important;padding:8px 0 10px;border-bottom:2px solid transparent;cursor:pointer}
[class*="st-key-view_"] label p {font-size:15px;font-weight:500;color:var(--pencil)}
[class*="st-key-view_"] label:hover p {color:var(--ink)}
[class*="st-key-view_"] label:has(input:checked) {border-bottom-color:var(--ink)}
[class*="st-key-view_"] label:has(input:checked) p {color:var(--ink);font-weight:700}

/* Every other short choice: a row of joined buttons */
div[role="radiogroup"] label > div:first-child {display:none}
div[role="radiogroup"] label:has(input:focus-visible) {outline:2px solid var(--ink);outline-offset:2px}
.stApp :not([class*="st-key-view_"]) > div > div[role="radiogroup"] {gap:0 !important;flex-wrap:wrap}
:not([class*="st-key-view_"]) > div > div[role="radiogroup"] label {margin:0 -1px 0 0 !important;padding:6px 12px;
  background:var(--sheet);border:1px solid var(--rule);cursor:pointer}
:not([class*="st-key-view_"]) > div > div[role="radiogroup"] label:first-child {border-radius:4px 0 0 4px}
:not([class*="st-key-view_"]) > div > div[role="radiogroup"] label:last-child {border-radius:0 4px 4px 0}
:not([class*="st-key-view_"]) > div > div[role="radiogroup"] label p {font-size:14px;font-weight:600;color:var(--pencil)}
:not([class*="st-key-view_"]) > div > div[role="radiogroup"] label:has(input:checked) {background:var(--ink);border-color:var(--ink);position:relative}
:not([class*="st-key-view_"]) > div > div[role="radiogroup"] label:has(input:checked) p {color:#fff}

[data-baseweb="select"] > div {background:var(--sheet);border-color:var(--rule);border-radius:4px}
.stButton button, .stDownloadButton button {background:var(--sheet);color:var(--ink);border:1.5px solid var(--ink);
  border-radius:4px;font-weight:600}
.stButton button:hover, .stDownloadButton button:hover {background:var(--ink);color:#fff}
.stButton button:hover p, .stDownloadButton button:hover p {color:#fff}

/* Ranked model list */
.rank {display:grid;grid-template-columns:38px minmax(0,1fr) 64px 58px minmax(60px,150px);align-items:center;gap:14px;
  padding:10px 0;border-top:1px solid #EDF0F3;font-size:14px}
.rank.head {border-top:none;font-size:12px;color:var(--pencil);padding:0 0 6px}
.rank .id {font-weight:700}
.rank .desc {white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rank .num {text-align:right}
.rank .bar {height:6px;background:#EDF0F3}
.rank .bar div {height:100%;background:#B7C0CA}
.rank.on .bar div {background:var(--ink)}
.notes p {font-size:14.5px;line-height:1.55;margin:0 0 12px}
.notes b {font-weight:600}
</style>""",
    unsafe_allow_html=True,
)
st.markdown(
    """<div class="mast"><div class="mark">Seclusion risk models</div>
<div class="by">Civil Rights Data Collection · Break Through Tech × Capital One</div></div>""",
    unsafe_allow_html=True,
)

METRICS = {
    "pr_auc": "PR-AUC",
    "pr_auc_lift": "Lift over prevalence",
    "recall_at_top10": "Recall in top 10%",
    "roc_auc": "ROC-AUC",
    "brier": "Brier score",
}
# Ink first, then muted pencil tones; the highlighter is reserved for emphasis.
COLORS = ["#1B2430", "#4C6A8A", "#9A7B2F", "#8A94A0", "#A4553A", "#2F6B5E"]
MUTED = "#C3CBD4"
MARKER = "#FFE45C"


def year_shades(labels):
    """Survey years are ordered, so shade them from pale (oldest) to ink (newest)."""
    ramp = ["#C3CBD4", "#8A94A0", "#4C6A8A", "#1B2430"]
    ordered = sorted(set(labels))
    return {y: ramp[max(0, len(ramp) - len(ordered) + i)] for i, y in enumerate(ordered)}


def chart(fig, key):
    fig.update_layout(
        template="plotly_white",
        font=dict(family="Atkinson Hyperlegible Next, -apple-system, sans-serif", size=13, color="#1B2430"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=6, r=12, t=30, b=10),
        legend_title_text="",
        colorway=COLORS,
        bargap=0.45,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, font=dict(size=12)),
        hoverlabel=dict(bgcolor="#1B2430", font_color="#fff", bordercolor="#1B2430", font_family="Atkinson Hyperlegible Next"),
    )
    fig.update_xaxes(gridcolor="#EDF0F3", zerolinecolor="#C3CBD4", linecolor="#C3CBD4", title_font_color="#66707C")
    fig.update_yaxes(gridcolor="#EDF0F3", zerolinecolor="#C3CBD4", title_font_color="#66707C")
    st.plotly_chart(
        fig,
        use_container_width=True,
        key=key,
        config={
            "displaylogo": False,
            "toImageButtonOptions": {"format": "png", "scale": 2},
        },
    )


def metric_cards(row, baseline):
    for col, name, fmt in zip(
        st.columns(4),
        ["pr_auc", "pr_auc_lift", "recall_at_top10", "roc_auc"],
        [".3f", ".2f", ".1%", ".3f"],
    ):
        value = format(row[name], fmt) + ("×" if name == "pr_auc_lift" else "")
        delta = (
            f"{row[name]-baseline[name]:+.3f} vs no-skill"
            if baseline is not None
            else None
        )
        col.metric(METRICS[name], value, delta=delta)


def model_chart(frame, selected, key, metric="pr_auc"):
    frame = frame.sort_values(metric, ascending=metric != "brier").copy()
    frame["focus"] = frame.model.map(
        lambda m: "Selected" if m == selected else "Other models"
    )
    fig = px.bar(
        frame,
        x=metric,
        y="model",
        orientation="h",
        color="focus",
        color_discrete_map={"Selected": COLORS[0], "Other models": MUTED},
        text=metric,
        labels={metric: METRICS[metric], "model": "Model"},
        hover_data=["roc_auc", "recall_at_top10"],
    )
    fig.update_traces(
        texttemplate="%{text:.3f}", textposition="outside", cliponaxis=False
    )
    fig.update_layout(showlegend=False, height=350)
    fig.update_xaxes(range=[0, max(float(frame[metric].max()) * 1.2, 0.01)])
    chart(fig, key)


def model_ranking(frame, selected, models):
    """Models ranked by PR-AUC, with lift over prevalence; the inspected model is marked."""
    frame = frame.sort_values("pr_auc", ascending=False)
    best = max(float(frame.pr_auc.max()), 1e-9)
    rows = ['<div class="rank head"><span>Model</span><span></span><span class="num">PR-AUC</span>'
            '<span class="num">Lift</span><span></span></div>']
    for r in frame.itertuples():
        on = r.model == selected
        desc = models.get(r.model, "")
        rows.append(
            f'<div class="rank{" on" if on else ""}">'
            f'<span class="id">{r.model}</span>'
            f'<span class="desc" title="{desc}">{f"<span class=hl>{desc}</span>" if on else desc}</span>'
            f'<span class="num">{r.pr_auc:.3f}</span>'
            f'<span class="num">{r.pr_auc_lift:.1f}×</span>'
            f'<span class="bar"><div style="width:{100 * r.pr_auc / best:.1f}%"></div></span>'
            "</div>"
        )
    st.markdown("".join(rows), unsafe_allow_html=True)
    st.caption("Lift is PR-AUC divided by the share of schools that reported seclusion. 1.0× means no better than chance.")


@st.cache_resource(show_spinner="Loading model…")
def cached_model(model_dir, model_id):
    return predict.load_model(model_dir, model_id)


@st.cache_data(show_spinner="Loading schools…", max_entries=2)
def cached_population(test_year, exclude_states):
    return predict.load_population(test_year, list(exclude_states))


@st.cache_data(show_spinner="Scoring schools…", max_entries=6)
def cached_ranked(model_dir, model_id, test_year, exclude_states):
    builder, model = cached_model(model_dir, model_id)
    frame = cached_population(test_year, exclude_states)
    return predict.ranked(frame, predict.predict(builder, model, frame))


def prediction_view(info, selected):
    st.subheader("Which schools does the model flag?")
    st.caption(
        f"{selected} · trained on "
        + " + ".join(year(y) for y in info["train_years"])
        + f' · scoring {year(info["test_year"])} schools. Each score is the predicted '
        "probability that a school reports any seclusion. It reflects associations in the "
        "data, not causes, and is not a next-year forecast."
    )
    missing = predict.missing_dependencies()
    model_dir = None if missing else predict.find_model_dir(info)
    if model_dir is None:
        st.info(
            "Predictions run only where this experiment's trained models and cleaned data "
            "are available. They are git-ignored and are not part of the shared dashboard. "
            "On a modeling machine, install `requirements.txt`, run "
            "`python scripts/download_data.py --all`, and train with "
            "`scripts/train_baseline.py` using this experiment's years."
            + (f" Missing packages: {', '.join(missing)}." if missing else "")
        )
        return
    exclude = tuple(sorted(info.get("exclude_states") or []))
    try:
        builder, model = cached_model(str(model_dir), selected)
        table = cached_ranked(str(model_dir), selected, info["test_year"], exclude)
        population = cached_population(info["test_year"], exclude)
    except Exception as error:  # Missing files or data must not break the other views.
        st.warning(f"Predictions are unavailable for {selected}: {error}")
        return

    top = table.head(max(1, round(len(table) * 0.1)))
    c = st.columns(4)
    c[0].metric("Schools scored", f"{len(table):,}")
    c[1].metric("Mean predicted risk", f"{table.predicted_risk.mean():.1%}")
    c[2].metric("Observed rate", f"{table.any_seclusion.mean():.1%}")
    c[3].metric(
        "Observed rate in top 10%",
        f"{top.any_seclusion.mean():.1%}",
        delta=f"{top.any_seclusion.mean() / max(table.any_seclusion.mean(), 1e-9):.1f}× overall",
        delta_color="off",
    )

    states = sorted(table.lea_state.dropna().unique())
    f1, f2, _ = st.columns([1, 1.4, 1.6], vertical_alignment="bottom")
    state = f1.selectbox("State", ["All states", *states], key="predict_state")
    count = f2.radio(
        "Schools to show", [25, 50, 100, 200], horizontal=True, key="predict_count"
    )
    shown = table if state == "All states" else table[table.lea_state.eq(state)]
    left, right = st.columns([1.5, 1])
    with left:
        st.markdown(f"#### Highest predicted risk · {state}")
        st.dataframe(
            shown.head(count).rename(
                columns={
                    "sch_name": "School",
                    "lea_name": "District",
                    "lea_state": "State",
                    "grade_band": "Grade band",
                    "enrollment_total": "Enrollment",
                    "any_seclusion": "Reported seclusion",
                }
            ).drop(columns=["combokey"]).assign(
                **{"Reported seclusion": lambda d: d["Reported seclusion"].map({1: "Yes", 0: "No"})}
            ),
            hide_index=True,
            use_container_width=True,
            column_order=[
                "School", "predicted_risk", "Reported seclusion", "State",
                "District", "Grade band", "Enrollment", "percentile",
            ],
            column_config={
                "predicted_risk": st.column_config.ProgressColumn(
                    "Predicted risk", format="%.3f", min_value=0.0, max_value=1.0
                ),
                "percentile": st.column_config.NumberColumn(
                    "Percentile", format="%.3f", help="Share of scored schools at or below this score"
                ),
                "Enrollment": st.column_config.NumberColumn(format="%d"),
            },
        )
        st.download_button(
            f"Download predictions · {state} (CSV)",
            shown.to_csv(index=False),
            file_name=f'crdc-predictions-{selected}-{info["test_year"]}-{state.replace(" ", "-").lower()}.csv',
            mime="text/csv",
        )
    with right:
        st.markdown("#### Reported seclusion by score decile")
        deciles = table.assign(
            decile=pd.qcut(table.predicted_risk.rank(method="first"), 10, labels=range(1, 11))
        ).groupby("decile", observed=True).agg(
            predicted=("predicted_risk", "mean"), observed=("any_seclusion", "mean")
        ).reset_index()
        fig = go.Figure(
            [
                go.Bar(x=deciles.decile, y=deciles.observed, name="Reported seclusion", marker_color=[MUTED] * 9 + [MARKER], marker_line=dict(color=COLORS[0], width=[0] * 9 + [1.5])),
                go.Scatter(x=deciles.decile, y=deciles.predicted, name="Mean predicted risk", mode="lines+markers", line=dict(color=COLORS[0], dash="dot", width=2), marker=dict(size=5)),
            ]
        )
        fig.update_layout(height=340, legend=dict(orientation="h", y=1.12))
        fig.update_xaxes(title="Predicted-risk decile (10 = highest)", dtick=1)
        fig.update_yaxes(title="Share reporting seclusion", tickformat=".0%")
        chart(fig, "predict_deciles")

    st.markdown("#### Look up a school")
    # Uses the State picked above. Across all states, list only the top-ranked schools
    # so the menu stays usable.
    options = (shown if state != "All states" else shown.head(500)).sort_values("sch_name")
    if options.empty:
        st.info("No scored schools in this state.")
        return
    key = st.selectbox(
        f"School in {state}" if state != "All states" else "School · 500 highest-risk nationally; pick a state above to see every school",
        options.combokey.tolist(),
        format_func=dict(zip(options.combokey, options.sch_name + " · " + options.lea_name)).get,
        key="predict_school",
    )
    school = table[table.combokey.eq(key)].iloc[0]
    m = st.columns(3)
    m[0].metric("Predicted risk", f"{school.predicted_risk:.1%}")
    m[1].metric("Higher than", f"{school.percentile:.0%} of schools")
    m[2].metric("Reported seclusion", "Yes" if school.any_seclusion else "No")

    with st.expander("What if this school's characteristics were different?"):
        row = population[population.combokey.eq(key)].iloc[0]
        enrollment0 = float(row.enrollment_total)
        psych0 = float(row.fte_psych) * 100 / enrollment0 if pd.notna(row.fte_psych) else 0.0
        social0 = float(row.fte_social) * 100 / enrollment0 if pd.notna(row.fte_social) else 0.0
        idea0 = float(row.pct_idea) if pd.notna(row.pct_idea) else 0.0
        cap = lambda name, now: round(max(builder.caps_.get(name, 5.0), now, 0.5), 2)
        w1, w2 = st.columns(2)
        enrollment = w1.number_input("Enrollment", 30, max(20000, int(enrollment0)), int(enrollment0), step=10, key=f"wi_enr_{key}")
        idea = w1.slider("Students with disabilities (IDEA, %)", 0.0, 100.0, round(idea0, 1), key=f"wi_idea_{key}")
        psych = w2.slider("Psychologists per 100 students", 0.0, cap("psych_p100", psych0), round(psych0, 2), key=f"wi_psych_{key}")
        social = w2.slider("Social workers per 100 students", 0.0, cap("social_p100", social0), round(social0, 2), key=f"wi_social_{key}")
        scenario = predict.predict(builder, model, predict.what_if(row, enrollment, psych, social, idea)).iloc[0]
        st.metric(
            "Scenario predicted risk",
            f"{scenario:.1%}",
            delta=f"{(scenario - school.predicted_risk) * 100:+.1f} pts vs actual data",
            delta_color="off",
        )
        st.caption(
            "Shows how the model's score responds to changed inputs. Staffing ratios above the "
            "training cap are capped. Missing values start at 0 in the scenario. The model "
            "learned associations, so this is not an estimate of what a staffing change would cause."
        )


@st.fragment(run_every="30s")
def dashboard():
    snapshots, errors = load_snapshots()
    if errors:
        st.warning(
            f"{len(errors)} unreadable result file(s) skipped. Last valid results remain available."
        )
    if not snapshots:
        st.info(
            "No completed experiments have been published yet. Run the baseline or export an existing report folder."
        )
        return
    by_id = {s["snapshot_id"]: s for s in snapshots}
    pinned = st.query_params.get("snapshot")
    if pinned and pinned not in by_id:
        st.error(
            "This presentation snapshot is unavailable. Remove the snapshot parameter from the URL to browse current results."
        )
        return
    latest = latest_experiments(snapshots)
    choices = {s["experiment_id"]: s for s in latest}
    if pinned:
        active = by_id[pinned]
        st.info(f"Presentation pinned · {label(active)} · {pinned[:12]}")
        if st.button("Return to latest results"):
            for key in ("snapshot", "view", "evaluation", "model"):
                if key in st.query_params:
                    del st.query_params[key]
            st.rerun()
    else:
        default = next(
            (
                s["experiment_id"]
                for s in latest
                if len(s["info"]["train_years"]) == 3
                and s["evaluation"] == "forward_temporal"
            ),
            latest[0]["experiment_id"],
        )
        ids = list(choices)
        exp = st.selectbox(
            "Training experiment",
            ids,
            index=ids.index(default),
            format_func=lambda k: label(choices[k]),
            key="experiment",
        )
        active = choices[exp]
    info = active["info"]
    left, middle, right = st.columns([3, 2, 1], vertical_alignment="bottom")
    models = list(info["models"])
    initial = st.query_params.get("model", "M5")
    if initial not in models:
        initial = models[0]
    # Short choices are buttons, not dropdowns. Clicking the active button clears it,
    # so fall back to the default instead of showing nothing.
    selected = left.radio(
        "Model",
        models,
        index=models.index(initial),
        horizontal=True,
        key=f'model_{active["experiment_id"]}',
    )
    modes = ["Temporal test", "District-grouped CV"]
    preferred = 1 if active["evaluation"] == "backward_temporal" else 0
    if pinned:
        preferred = 1 if st.query_params.get("evaluation") == "cv_mean" else 0
    mode = middle.radio(
        "Evaluation",
        modes,
        index=preferred,
        horizontal=True,
        disabled=bool(pinned),
        key=f'eval_{active["experiment_id"]}_{bool(pinned)}',
    )
    field = "test" if mode == modes[0] else "cv_mean"
    if right.button(
        "Pin presentation",
        help="Preserve this completed result in the URL. New runs will not replace it.",
    ):
        st.query_params["snapshot"] = active["snapshot_id"]
        st.query_params["model"] = selected
        st.query_params["view"] = "Presentation"
        st.query_params["evaluation"] = field
        st.rerun()
    if pinned and st.query_params.get("evaluation") in ["test", "cv_mean"]:
        # Keep the pinned presentation's evaluation explicit, independently of widget defaults.
        field = st.query_params["evaluation"]
        mode = modes[0 if field == "test" else 1]
    frame = scores(active, field)
    row = frame.set_index("model").loc[selected]
    baseline = frame.set_index("model").loc["M0"] if "M0" in models else None
    timestamp = (
        pd.Timestamp(active["results_saved_at"])
        .tz_convert("America/Los_Angeles")
        .strftime("%b %-d, %Y")
    )
    if active["evaluation"] == "backward_temporal" and field == "test":
        st.warning(
            "Backward-year test: this model trained on a newer year and scored an older year. Do not compare it as a forward temporal test."
        )
    if info.get("fast"):
        st.warning("Reduced-size exploratory run; not a full baseline evaluation.")
    scope = (
        f'{year(info["test_year"])} test · {info["test_rows"]:,} schools · {info["test_positives"]:,} reported seclusion'
        if field == "test"
        else f'{info["cv_folds"]}-fold district-grouped CV · fold means'
    )
    st.markdown(
        f'<div class="status">{scope} · snapshot {active["snapshot_id"][:12]} · saved {timestamp}'
        + (" · <b>pinned</b>" if pinned else "")
        + "</div>",
        unsafe_allow_html=True,
    )
    views = ["Overview", "Compare models", "Predict", "Data quality", "Presentation"]
    default_view = st.query_params.get("view", "Overview")
    view = st.radio(
        "Explore",
        views,
        index=views.index(default_view) if default_view in views else 0,
        horizontal=True,
        key=f"view_{bool(pinned)}",
        label_visibility="collapsed",
    )
    if view in ["Overview", "Presentation"]:
        st.markdown(
            f'<div class="finding"><div class="meta">{selected} · {info["models"][selected]}</div>'
            f'<div class="claim">Among the 10% of schools {selected} ranks highest, it finds '
            f'<span class="hl">{row.recall_at_top10:.0%} of all schools that reported seclusion</span>.</div>'
            f'<p class="note">Picking schools at random would find about 10%. The model sees school '
            "characteristics from the same year, so this measures how well it recognises the pattern, "
            "not a forecast or a cause.</p></div>",
            unsafe_allow_html=True,
        )
        metric_cards(row, baseline)
        st.write("")
        c1, c2 = st.columns([1.6, 1], gap="large")
        with c1, st.container(key="sheet_rank"):
            st.markdown("#### All models, ranked")
            model_ranking(frame, selected, info["models"])
        with c2, st.container(key="sheet_notes"):
            st.markdown("#### Reading the numbers")
            st.markdown(
                '<div class="notes">'
                "<p><b>Target.</b> Whether a school reported any seclusion: yes or no, not how many incidents.</p>"
                f"<p><b>Lift {row.pr_auc_lift:.1f}×.</b> {selected}'s precision–recall score is {row.pr_auc_lift:.1f} times what chance would give.</p>"
                "<p><b>State matters.</b> Models with state do much better. That may partly reflect how each state reports, not only school differences.</p>"
                "</div>",
                unsafe_allow_html=True,
            )
        if view == "Presentation":
            st.info(
                "Use Pin presentation before presenting or sharing the URL. Charts can be downloaded as PNGs from their toolbar."
            )
        with st.expander("Model definitions and metric guide"):
            st.table(
                pd.DataFrame(
                    [
                        {"Model": m, "Definition": desc}
                        for m, desc in info["models"].items()
                    ]
                )
            )
            st.markdown(
                "**PR-AUC:** average precision; higher is better. **Lift:** PR-AUC / prevalence. "
                "**Recall in top 10%:** share of positive schools captured in the top-scored tenth. "
                "**ROC-AUC:** ranking discrimination. **Brier:** probability error; lower is better. "
                "CV lift is the mean of fold lifts, not the ratio of aggregate means."
            )
    elif view == "Compare models":
        st.subheader("Compare models")
        a, b = st.columns([2, 3])
        chosen = a.pills(
            "Models to compare",
            models,
            selection_mode="multi",
            default=models,
            key=f'compare_{active["experiment_id"]}',
        )
        metric = b.radio(
            "Metric", list(METRICS), format_func=METRICS.get, horizontal=True, key="compare_metric"
        )
        if chosen:
            model_chart(
                frame[frame.model.isin(chosen)], selected, "comparison_models", metric
            )
            st.dataframe(
                frame[frame.model.isin(chosen)][["model", *METRICS]].rename(columns={"model": "Model", **METRICS}),
                hide_index=True,
                use_container_width=True,
            )
        else:
            st.info("Select at least one model to display the comparison.")
        st.markdown("#### Training-year comparison · latest published forward tests")
        candidates = [
            s
            for s in latest
            if s["evaluation"] == "forward_temporal"
            and s["info"]["test_year"] == info["test_year"]
            and selected in s["info"]["models"]
            and not s["info"].get("fast")
            and s["info"].get("exclude_states", []) == info.get("exclude_states", [])
            and s["info"]["test_rows"] == info["test_rows"]
        ]
        rows = []
        for s in candidates:
            r = scores(s).set_index("model").loc[selected].to_dict()
            rows.append(
                {
                    "Training years": "<br>".join(
                        year(y) for y in s["info"]["train_years"]
                    ),
                    **r,
                }
            )
        if rows:
            chart(
                px.bar(
                    pd.DataFrame(rows),
                    x=metric,
                    y="Training years",
                    orientation="h",
                    color_discrete_sequence=[COLORS[0]],
                    labels={metric: METRICS[metric]},
                ),
                "year_comparison",
            )
            st.caption(
                "Same test-year label and row count; historical runs lack input hashes. Verify identical test data before interpreting small differences. This panel uses latest snapshots even when the inspected result is pinned."
            )
        if field == "test":
            st.markdown("#### Calibration · predicted vs observed")
            cal = pd.DataFrame(active["tables"]["calibration"])
            cal = cal[cal.model.isin(chosen) & cal["count"].gt(0)]
            if len(cal):
                fig = px.line(
                    cal,
                    x="mean_predicted",
                    y="observed_rate",
                    color="model",
                    markers=True,
                    hover_data=["count"],
                    labels={
                        "mean_predicted": "Mean predicted probability",
                        "observed_rate": "Observed positive share",
                    },
                    color_discrete_sequence=COLORS,
                )
                fig.add_trace(
                    go.Scatter(
                        x=[0, 1],
                        y=[0, 1],
                        mode="lines",
                        name="Perfect calibration",
                        line=dict(dash="dash", color="#94a3b8"),
                    )
                )
                chart(fig, "calibration")
        if info["test_new_school_rows"] and field == "test":
            st.markdown("#### Schools absent from this training set")
            new = pd.DataFrame(active["tables"]["new_schools"])
            st.dataframe(
                new[new.model.isin(chosen)][["model", "n", "positives", *METRICS]].rename(columns={"model": "Model", "n": "Schools", "positives": "Positives", **METRICS}),
                hide_index=True,
                use_container_width=True,
            )
            st.caption(
                "This cohort changes with the training years; its scores are not directly comparable across experiments."
            )
        context_path = DATA / "context.json"
        if context_path.exists():
            context = json.loads(context_path.read_text())
            common = [
                r
                for r in context["common_new_schools"]
                if r["snapshot_id"] == active["snapshot_id"]
            ]
            if common and selected == "M5" and field == "test":
                st.markdown("#### Fixed new-school cohort · November 4 comparison")
                st.caption(
                    "The same 2,241 schools / 128 positives, absent from all three older training datasets. Historical snapshot comparison; not recomputed for new runs."
                )
                st.dataframe(
                    pd.DataFrame(context["common_new_schools"]).drop(
                        columns=["snapshot_id"]
                    ),
                    hide_index=True,
                    use_container_width=True,
                )
    elif view == "Predict":
        prediction_view(info, selected)
    elif view == "Data quality":
        st.subheader("Which schools are in the data")
        rows = []
        for code, steps in active["filters"].items():
            rows.extend(
                {"Year": year(code), "Filter": step.replace("_", " "), "Schools": n}
                for step, n in steps.items()
            )
        if rows:
            chart(
                px.bar(
                    pd.DataFrame(rows),
                    x="Filter",
                    y="Schools",
                    color="Year",
                    barmode="group",
                    color_discrete_map=year_shades(r["Year"] for r in rows),
                ),
                "filters",
            )
            st.caption(
                "Filter counts start from the loaded analysis file, not the full CRDC roster. Unknown outcomes are never counted as zero."
            )
        st.markdown("#### Missing student-group shares · test population")
        missing = pd.DataFrame(active["tables"]["missingness"])
        st.dataframe(
            missing[missing.model.eq(selected)][["subset", "n", "positives", *METRICS]].rename(columns={"subset": "Subset", "n": "Schools", "positives": "Positives", **METRICS}),
            hide_index=True,
            use_container_width=True,
        )
        context_path = DATA / "context.json"
        if context_path.exists():
            context = json.loads(context_path.read_text())
            st.markdown("#### 2020–21 reporting gaps · fixed data audit")
            states = pd.DataFrame(context["state_missingness"]).sort_values(
                "missing_share", ascending=False
            )
            fig = px.bar(
                states.head(15),
                x="lea_state",
                y="missing_share",
                hover_data=["schools", "missing_outcome"],
                labels={
                    "lea_state": "State / territory",
                    "missing_share": "Schools with unknown outcome",
                },
                color_discrete_sequence=[COLORS[2]],
            )
            fig.update_yaxes(tickformat=".0%")
            chart(fig, "state_missingness")
            st.caption(
                "November 4, 2026 snapshot of the full 2020–21 cleaned roster; not a live audit of newly trained inputs. Missingness varies substantially by state."
            )
    st.divider()
    with st.expander("Provenance, limitations, and downloads"):
        st.write(active["provenance"])
        st.write(
            "State is an important predictor and may capture reporting differences. These results show associations, not evidence that changing staffing causes a change in seclusion. Training-year comparisons on the same test year are exploratory."
        )
        st.json(
            {
                k: info[k]
                for k in (
                    "train_years",
                    "test_year",
                    "seed",
                    "cv_folds",
                    "input_sha256",
                    "training_code_sha256",
                    "versions",
                )
                if k in info
            }
        )
        st.download_button(
            "Download selected metrics (CSV)",
            frame.to_csv(index=False),
            file_name=f'crdc-{active["snapshot_id"][:12]}-{field}.csv',
            mime="text/csv",
        )
        st.download_button(
            "Download complete result snapshot",
            json.dumps(active, indent=2),
            file_name=f'crdc-{active["snapshot_id"][:12]}.json',
            mime="application/json",
        )
    st.caption(
        "Seclusion risk models · research and presentation tool · this page never starts a training run."
    )


dashboard()
