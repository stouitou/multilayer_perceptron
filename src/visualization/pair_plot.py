import pandas as pd
from src.helpers.plotting import create_pair_plot, prepare_plot_data


def pair_plot(
        dataset: pd.DataFrame
) -> None:

    data, features, labels = prepare_plot_data(dataset)

    create_pair_plot(
        data,
        features,
        labels,
    )
