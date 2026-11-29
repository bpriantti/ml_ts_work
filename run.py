from pathlib import Path
from src.pipeline import run_pipeline, PipelineConfig

def main():
    # define paths
    base_dir = Path.cwd().parent
    dataset_path = base_dir / "ml_ts_work" / "datasets" / "3.O20-G" / "O20" / "Actual Generation per Production Type" / "CTY_O20"
    
    events_path = Path("datasets/events.csv")
    output_path = Path("results")

    # explicit experiment contract
    experiment_contract = PipelineConfig(
        scope="top10",
        frequency="monthly",
        corr_window=12,
        corr_step=1,
        corr_threshold=0.6,
        mp_window=24,
        mp_top_k=5,
        mp_exclusion=6,
        decay_months=1,
        tolerance_months=2
    )

    print("Starting experiment...")
    print(f"Dataset: {dataset_path}")
    print(f"Output:  {output_path}")
    
    # run pipeline
    run_pipeline(
        dataset_path=dataset_path, 
        events_path=events_path, 
        base_output_path=output_path, 
        config=experiment_contract
    )

if __name__ == "__main__":
    main()