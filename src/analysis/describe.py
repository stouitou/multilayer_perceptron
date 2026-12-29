import pandas as pd
from tabulate import tabulate
from src.helpers.statistics import get_statistics


def describe(
        dataset: pd.DataFrame
) -> None:

    statistics: dict[str, list[str | float]] | None = get_statistics(dataset)
    if statistics is None:
        raise TypeError

    print(
        tabulate(
            statistics,
            floatfmt=".3f"
        )
    )
