import matplotlib.pyplot as plt
from pathlib import Path


class DataVisualizer:

    def __init__(self):
        self.output_dir = Path("reports/charts")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def create_charts(self, df):
        numeric_columns = df.select_dtypes(include="number").columns.tolist()

        if not numeric_columns:
            raise ValueError("No numerical columns available for charts")

        # 1. Line Chart
        df[numeric_columns[0]].plot(kind="line", title="Line Chart")
        plt.savefig(self.output_dir / "line_chart.png")
        plt.close()

        # 2. Bar Chart
        df[numeric_columns[0]].head(10).plot(kind="bar", title="Bar Chart")
        plt.savefig(self.output_dir / "bar_chart.png")
        plt.close()

        # 3. Histogram
        df[numeric_columns[0]].plot(kind="hist", title="Histogram")
        plt.savefig(self.output_dir / "histogram.png")
        plt.close()

        # 4. Scatter Plot
        if len(numeric_columns) >= 2:
            df.plot(
                kind="scatter",
                x=numeric_columns[0],
                y=numeric_columns[1],
                title="Scatter Plot"
            )
            plt.savefig(self.output_dir / "scatter_plot.png")
            plt.close()

        # 5. Box Plot
        df[numeric_columns].plot(kind="box", title="Box Plot")
        plt.savefig(self.output_dir / "box_plot.png")
        plt.close()

        print("All 5 charts saved successfully!")