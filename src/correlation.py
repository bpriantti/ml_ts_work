import numpy as np
import pandas as pd

def compute_window_correlations(df, window=12, step=1, threshold=0.6):
    results = {}
    counter = 1
    for i in range(window, len(df) + 1, step):

        window_df = df.iloc[i - window:i]
        timestamp = df.index[i - 1]
        valid_cols = [c for c in df.columns if window_df[c].std() > 0]

        corr = window_df[valid_cols].corr().fillna(0).reindex(index=df.columns, columns=df.columns, fill_value=0)
        upper_mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
        edges = []

        for j in range(len(corr.columns)):
            for k in range(j + 1, len(corr.columns)):
                rho = corr.iloc[j, k]
                if abs(rho) > threshold:
                    edges.append({"node_a": corr.columns[j], "node_b": corr.columns[k], "weight": rho})

        results[f"window_{counter}"] = {"timestamp": timestamp,
                                         "matrix": corr,
                                         "matrix_upper": corr.where(upper_mask),
                                         "edges": pd.DataFrame(edges),
                                         "data": window_df[valid_cols]}
        counter += 1
    return results