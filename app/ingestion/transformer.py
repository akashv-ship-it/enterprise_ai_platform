import pandas as pd


class DataTransformer:

    def join_data(self, df1, df2, on, how="inner"):
        return pd.merge(
            df1,
            df2,
            on=on,
            how=how
        )

    def aggregate_data(self, df, group_column, agg_column, operation="sum"):
        return df.groupby(group_column).agg(
            {agg_column: operation}
        ).reset_index()