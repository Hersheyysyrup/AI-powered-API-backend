import kagglehub
import shutil
from pathlib import Path

path = Path(
    kagglehub.dataset_download(
        "stephanmatzka/predictive-maintenance-dataset-ai4i-2020"
    )
)

csv_file = next(path.rglob("*.csv"))

destination = Path("data/ai4i2020.csv")
shutil.copy2(csv_file, destination)

print(f"Dataset saved at: {destination}")