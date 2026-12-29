import sys
import pandas as pd
from src.analysis.describe import describe
from src.helpers.data import load_csv_dataset
from src.visualization.pair_plot import pair_plot


def main(
        argc: int,
        argv: list[str]
) -> int:

    if argc != 2:
        print(f"Usage: {argv[0]} <dataset>.")
        return 1

    dataset: pd.DataFrame | None = load_csv_dataset(argv[1])
    if dataset is None:
        return 1

    try:
        describe(dataset)
    except TypeError:
        return 1

    pair_plot(dataset)

    return 0


if __name__ == "__main__":

    sys.exit(main(len(sys.argv), sys.argv))
