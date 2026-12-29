from pathlib import Path


DATA_DIR_NAME = "data"
DATA_DIR_PATH = Path(__file__).parent / DATA_DIR_NAME
DATASET_TRAIN_PATH = DATA_DIR_PATH / "data_train"
DATASET_TEST_PATH = DATA_DIR_PATH / "data_test"

COLORMAP = {
    "B": "green",
    "M": "red"
}
