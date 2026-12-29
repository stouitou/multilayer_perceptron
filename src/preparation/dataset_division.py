import pandas as pd
from config import (
    DATA_DIR_PATH,
    DATASET_TEST_PATH,
    DATASET_TRAIN_PATH
)


def dataset_division(
        dataset: pd.DataFrame
) -> None:

    split_idx = int(len(dataset) * 80 // 100)
    train_df = dataset.iloc[:split_idx]
    test_df = dataset.iloc[split_idx:]

    DATA_DIR_PATH.mkdir(parents=True, exist_ok=True)
    train_df.to_csv(DATASET_TRAIN_PATH, header=False, index=False)
    test_df.to_csv(DATASET_TEST_PATH, header=False, index=False)
