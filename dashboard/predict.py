"""School-level predictions from locally trained baseline models.

The rest of the dashboard reads only committed aggregate snapshots. Predictions need two
git-ignored inputs that exist only on a machine that has trained the baseline:

    models/baseline/<run>/<model>.joblib   (FeatureBuilder, fitted model) pairs
    data/processed/<year>/schools_<year>_analysis.csv

scikit-learn and joblib are imported lazily, so the hosted dashboard keeps working without
them and simply reports that predictions are unavailable.
"""

from __future__ import annotations

from pathlib import Path
import json
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "baseline"
DATA_DIR = ROOT / "data" / "processed"

DISPLAY_COLUMNS = ["sch_name", "lea_name", "lea_state", "grade_band", "enrollment_total"]


def _scripts_on_path():
    # Pickled models reference baseline_features.FeatureBuilder by module name.
    scripts = str(ROOT / "scripts")
    if scripts not in sys.path:
        sys.path.insert(0, scripts)


def missing_dependencies():
    """Names of the packages predictions need that are not installed."""
    missing = []
    for name in ("joblib", "sklearn"):
        try:
            __import__(name)
        except ImportError:
            missing.append(name)
    return missing


def _same_run(local, info):
    keys = ("train_years", "test_year", "seed", "cv_folds")
    return all(local.get(k) == info.get(k) for k in keys) and bool(
        local.get("fast")
    ) == bool(info.get("fast")) and sorted(local.get("exclude_states") or []) == sorted(
        info.get("exclude_states") or []
    )


def find_model_dir(info, reports=REPORTS, root=ROOT):
    """The local model folder trained with the same settings as this snapshot, or None.

    Matches the snapshot against every local reports/baseline/**/run_info.json, whose
    model_dir field records where training saved the models.
    """
    for path in sorted(Path(reports).glob("**/run_info.json")):
        try:
            local = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        if not _same_run(local, info) or not local.get("model_dir"):
            continue
        folder = Path(local["model_dir"])
        if not folder.is_absolute():
            folder = Path(root) / folder
        if folder.is_dir() and any(folder.glob("*.joblib")):
            return folder
    return None


def load_model(model_dir, model_id):
    """(FeatureBuilder, model) saved by scripts/train_baseline.py."""
    _scripts_on_path()
    import joblib

    path = Path(model_dir) / f"{model_id}.joblib"
    if not path.is_file():
        raise FileNotFoundError(f"{path.name} was not saved for this run")
    return joblib.load(path)


def load_population(test_year, exclude_states=(), data_dir=DATA_DIR):
    """Test-year schools after the same filters training used, with the observed outcome."""
    _scripts_on_path()
    import baseline_features as bf

    frame, _ = bf.apply_modeling_filters(
        bf.load_year(test_year, Path(data_dir)), exclude_states
    )
    frame = frame.copy()
    frame["any_seclusion"] = bf.make_target(frame).to_numpy()
    return frame


def predict(builder, model, frame):
    """Predicted probability that each school reports any seclusion."""
    return pd.Series(
        model.predict_proba(builder.transform(frame))[:, 1],
        index=frame.index,
        name="predicted_risk",
    )


def ranked(frame, risk):
    """Schools ordered by predicted risk, with the share of schools scored at or below."""
    out = frame[["combokey", *DISPLAY_COLUMNS, "any_seclusion"]].copy()
    out["predicted_risk"] = risk
    out["percentile"] = risk.rank(pct=True, method="max")
    return out.sort_values("predicted_risk", ascending=False).reset_index(drop=True)


def what_if(row, enrollment, psych_p100, social_p100, pct_idea):
    """One school's raw row with staffing ratios and enrollment changed.

    Staffing is entered per 100 students and converted back to FTE counts, because the
    FeatureBuilder computes the ratios (and applies its training caps) itself.
    """
    changed = row.copy()
    changed["enrollment_total"] = enrollment
    changed["fte_psych"] = psych_p100 * enrollment / 100
    changed["fte_social"] = social_p100 * enrollment / 100
    changed["pct_idea"] = pct_idea
    return changed.to_frame().T.reset_index(drop=True)
