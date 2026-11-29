import numpy as np
import pandas as pd
import stumpy


def detect_metric_anomalies(
    df_metrics: pd.DataFrame,
    window_size: int = 12,
    top_k: int = 3,
    exclusion_zone: int = 6,
) -> pd.DataFrame:
    """Detect anomalies per metric via Matrix Profile with exclusion zones."""
    results = []

    for metric in df_metrics.columns:
        series = df_metrics[metric].values.astype(float)
        scores = stumpy.stump(series, m=window_size)[:, 0].astype(float)
        sorted_idx = np.argsort(scores)[::-1]

        selected = []
        for idx in sorted_idx:
            if not np.isfinite(scores[idx]):
                continue
            if any(abs(idx - s) < exclusion_zone for s in selected):
                continue

            selected.append(idx)
            end_idx = min(int(idx) + window_size - 1, len(df_metrics) - 1)
            results.append({
                "timestamp": df_metrics.index[end_idx],
                "metric": metric,
                "anomaly_score": float(scores[idx]),
            })

            if len(selected) >= top_k:
                break

    return pd.DataFrame(results).sort_values("timestamp").reset_index(drop=True)



def add_anomaly_flag(
    df_metrics: pd.DataFrame, 
    anomalies_df: pd.DataFrame, 
    decay_months: int = 2
) -> pd.DataFrame:
    """Add binary anomaly flags, propagating active anomalies for `decay_months`."""
    df = df_metrics.copy()
    df["anomaly_metrics"] = ""
    df["anomaly_score"] = 0.0
    df["anomaly_active"] = 0

    if anomalies_df.empty:
        return df

    anomaly_dict = anomalies_df.groupby("timestamp")["metric"].apply(list).to_dict()
    score_dict = anomalies_df.groupby("timestamp")["anomaly_score"].max().to_dict()

    for date, metrics in anomaly_dict.items():
        if date not in df.index:
            continue

        # Marca o mês da anomalia
        df.loc[date, "anomaly_metrics"] = ", ".join(metrics)
        df.loc[date, "anomaly_score"] = score_dict[date]
        df.loc[date, "anomaly_active"] = 1

        # Propaga o "alarme" para os meses seguintes
        idx = df.index.get_loc(date)
        for offset in range(1, decay_months + 1):
            if idx + offset < len(df):
                future_date = df.index[idx + offset]
                df.loc[future_date, "anomaly_active"] = 1

    return df