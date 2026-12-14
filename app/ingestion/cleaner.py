import pandas as pd


class DataCleaner:

    def clean(self, df):

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Handle missing numerical values
        numerical_columns = df.select_dtypes(
            include=["number"]
        ).columns

        for column in numerical_columns:
            df[column] = df[column].fillna(
                df[column].median()
            )

        # Handle missing categorical values
        categorical_columns = df.select_dtypes(
            include=["object"]
        ).columns

        for column in categorical_columns:
            df[column] = df[column].fillna("Unknown")

        # Remove extra spaces
        for column in categorical_columns:
            df[column] = df[column].apply(
                lambda x: x.strip() if isinstance(x, str) else x
            )

        return df