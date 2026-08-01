from pathlib import Path
import pandas as pd

def extract_data():
     """
    Reads the raw logistics dataset and returns a pandas DataFrame.
    """
     project_root = Path(__file__).resolve().parent.parent

     file_path = (
            project_root
            / "data"
            / "raw"
            / "logistics_classification_dataset.csv"
        )

     df = pd.read_csv(file_path)

     return df



     


