from pathlib import Path
import numpy as np
import pandas as pd


def load_events(filepath: str | Path = "data/events.csv") -> pd.DataFrame:
    """Load ground-truth events from a CSV file."""
    events_df = pd.read_csv(filepath)
    events_df["event_date"] = pd.to_datetime(events_df["month"] + "-01")
    return events_df


def match_events_to_anomalies(
    metrics_df: pd.DataFrame, 
    events_df: pd.DataFrame, 
    tolerance_months: int = 2
) -> pd.DataFrame:
    """Cross-reference historical events with detected anomalies."""
    matches = []

    for row in events_df.itertuples():
        start = row.event_date - pd.DateOffset(months=tolerance_months)
        end = row.event_date + pd.DateOffset(months=tolerance_months)
        
        # Filter the metrics data for the event window with active anomalies
        window_df = metrics_df.loc[
            (metrics_df.index >= start) & 
            (metrics_df.index <= end) & 
            (metrics_df["anomaly_active"] == 1)
        ]
        
        matches.append({
            "event_date": row.event_date,
            "event": row.event,
            "category": row.category,
            "matched": not window_df.empty,
            "anomaly_metrics": ", ".join(window_df["anomaly_metrics"].dropna().unique()) if not window_df.empty else ""
        })

    return pd.DataFrame(matches).sort_values("event_date").reset_index(drop=True)


def _is_near_event(date: pd.Timestamp, events_df: pd.DataFrame, tolerance_months: int) -> bool:
    """Check if a given date falls within the tolerance window of any event."""
    start = date - pd.DateOffset(months=tolerance_months)
    end = date + pd.DateOffset(months=tolerance_months)
    return not events_df[(events_df["event_date"] >= start) & (events_df["event_date"] <= end)].empty


def evaluate(
    metrics_df: pd.DataFrame, 
    events_df: pd.DataFrame, 
    tolerance_months: int = 2, 
    n_iter: int = 1000, 
    seed: int = 42
) -> dict:
    """Calculate precision and compare against a random baseline using z-score."""
    
    # 1. Method Precision
    anomaly_dates = metrics_df[metrics_df["anomaly_active"] == 1].index
    n_anomalies = len(anomaly_dates)

    if n_anomalies == 0:
        return {"n_anomalies": 0, "precision": 0.0, "random_mean": 0.0, "random_std": 0.0, "z_score": 0.0}

    method_hits = sum(_is_near_event(d, events_df, tolerance_months) for d in anomaly_dates)
    method_precision = method_hits / n_anomalies

    # 2. Random Baseline
    rng = np.random.default_rng(seed) # Guarantees reproducibility
    random_precisions = []
    
    for _ in range(n_iter):
        random_dates = rng.choice(metrics_df.index, size=n_anomalies, replace=False)
        random_hits = sum(_is_near_event(d, events_df, tolerance_months) for d in random_dates)
        random_precisions.append(random_hits / n_anomalies)

    random_mean = float(np.mean(random_precisions))
    random_std = float(np.std(random_precisions))
    z_score = float((method_precision - random_mean) / random_std) if random_std > 0 else 0.0

    return {
        "n_anomalies": n_anomalies,
        "precision": method_precision,
        "random_mean": random_mean,
        "random_std": random_std,
        "z_score": z_score
    }