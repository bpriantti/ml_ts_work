import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler


def time_series_proprocessing(dataset: pd.DataFrame) -> pd.DataFrame:
    """Detrend (log1p + diff) and standardize the given columns."""
    dataset_diff = np.log1p(dataset).diff().dropna()

    scaler = StandardScaler()
    dataset_scaled = pd.DataFrame(scaler.fit_transform(dataset_diff), index=dataset_diff.index, columns=dataset_diff.columns,)

    return dataset_scaled