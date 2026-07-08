import pandas as pd


class Transformer:

    def transform(self, df):

        df = df.copy()

        # Remove extra spaces from column names
        df.columns = df.columns.str.strip()

        # Rename columns to match database
        rename_columns = {
            "EXTENDED LONGDESC": "EXTENDEDLONGDESC"
        }

        df.rename(columns=rename_columns, inplace=True)

        # Automatically rename RATE2024, RATE2025, RATE2026...
        for column in df.columns:

            if column.startswith("RATE"):
                df.rename(columns={column: "RATE"}, inplace=True)

        # Replace NaN with None
        df = df.where(pd.notnull(df), None)

        return df