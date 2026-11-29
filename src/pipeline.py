import json
import time
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Tuple
from datetime import datetime

import pandas as pd

from src.wrangling import build_dataset
from src.preprocessing import time_series_proprocessing
from src.correlation import compute_window_correlations
from src.network import compute_network_metrics_timeseries
from src.anomaly import detect_metric_anomalies, add_anomaly_flag
from src.evaluation import load_events, match_events_to_anomalies, evaluate

@dataclass
class PipelineConfig:
    """Centralized hyperparameters for the anomaly detection pipeline."""
    scope: str = "top10"
    frequency: str = "monthly"
    corr_window: int = 12
    corr_step: int = 1
    corr_threshold: float = 0.6
    mp_window: int = 24
    mp_top_k: int = 5
    mp_exclusion: int = 6
    decay_months: int = 1
    tolerance_months: int = 2

def run_pipeline(
    dataset_path: Path,
    events_path: Path, 
    base_output_path: Path, 
    config: PipelineConfig = PipelineConfig()
) -> Tuple[pd.DataFrame, pd.DataFrame, dict]:
    """Run the full pipeline: anomaly detection and evaluation.
    
    Returns:
        Tuple containing (graph_metrics, events_match_df, stats)
    """
    
    # --- 1. Criação da pasta do experimento e início do timer ---
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    exp_dir = base_output_path / f"exp_{timestamp}"
    exp_dir.mkdir(parents=True, exist_ok=True)
    
    start_time = time.time()
    
    print("[1/7] Loading and preprocessing data...")
    raw_data = build_dataset(dataset_path, scope=config.scope, frequency=config.frequency)
    preprocessed_data = time_series_proprocessing(dataset=raw_data)

    print("[2/7] Computing rolling correlations...")
    windows = compute_window_correlations(
        df=preprocessed_data, 
        window=config.corr_window, 
        step=config.corr_step,
        threshold=config.corr_threshold
    )

    print("[3/7] Extracting network metrics...")
    network_metrics = compute_network_metrics_timeseries(windows=windows)

    print("[4/7] Detecting anomalies (Matrix Profile)...")
    anomalies = detect_metric_anomalies(
        df_metrics=network_metrics, 
        window_size=config.mp_window, 
        top_k=config.mp_top_k, 
        exclusion_zone=config.mp_exclusion
    )

    print("[5/7] Adding anomaly flags...")
    final_metrics = add_anomaly_flag(  
        df_metrics=network_metrics, 
        anomalies_df=anomalies, 
        decay_months=config.decay_months
    )

    print("[6/7] Evaluating against historical events...")
    events_df = load_events(events_path)
    events_match = match_events_to_anomalies(final_metrics, events_df, config.tolerance_months)
    stats = evaluate(final_metrics, events_df, config.tolerance_months)

    # --- 2. Fim do timer e exportação dos resultados ---
    elapsed_time = time.time() - start_time
    
    print(f"[7/7] Exporting results to {exp_dir}...")
    
    # Salva o log do experimento (Inputs + Tempo)
    metadata = {
        "execution_time_seconds": round(elapsed_time, 2),
        "dataset_path": str(dataset_path),
        "events_path": str(events_path),
        "config": asdict(config)
    }
    with open(exp_dir / "metadata.json", "w") as f:
        json.dump(metadata, f, indent=4)

    # Salva os CSVs e o JSON de estatísticas
    final_metrics.to_csv(exp_dir / "network_metrics.csv")  # <-- Corrigido aqui
    events_match.to_csv(exp_dir / "matched_events.csv", index=False)

    with open(exp_dir / "evaluation_stats.json", "w") as f:
        json.dump(stats, f, indent=4)

    print(f"Pipeline complete in {elapsed_time:.2f}s.")