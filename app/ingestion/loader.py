import pandas as pd
from pathlib import Path


class DataIngestion:

    def load_csv(self, file_path):
        return pd.read_csv(file_path)

    def load_excel(self, file_path):
        return pd.read_excel(file_path)

    def load_json(self, file_path):
        return pd.read_json(file_path)

    def load_file(self, file_path):
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        extension = file_path.suffix.lower()

        if extension == ".csv":
            return self.load_csv(file_path)

        elif extension in [".xlsx", ".xls"]:
            return self.load_excel(file_path)

        elif extension == ".json":
            return self.load_json(file_path)

        else:
            raise ValueError("Unsupported file format")
