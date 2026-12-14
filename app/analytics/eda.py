import pandas as pd


class DataAnalyzer:

    def analyze(self, df):
        summary = {
            "rows": len(df),
            "columns": len(df.columns),
            "missing_values": df.isnull().sum().to_dict(),
            "duplicates": int(df.duplicated().sum()),
            "data_types": df.dtypes.astype(str).to_dict(),
            "statistics": df.describe(include="all").to_dict()
        }

        return summary