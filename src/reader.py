import os
import pandas as pd

from config_loader import ConfigLoader


class Reader:

    def __init__(self):
        self.config = ConfigLoader().load()

    def read_files(self):

        project_root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        input_folder = os.path.join(
            project_root,
            self.config["folders"]["input"]
        )

        dataframes = []

        files = os.listdir(input_folder)

        for file in files:

            if file.endswith(".xlsx") or file.endswith(".csv"):

                file_path = os.path.join(input_folder, file)

                print(f"\nReading File : {file}")

                if file.endswith(".xlsx"):

                    df = pd.read_excel(
                        file_path,
                        skiprows=4
                    )

                else:

                    df = pd.read_csv(
                        file_path,
                        skiprows=4
                    )

                print("\nColumns:")
                print(df.columns.tolist())

                print("\nFirst 5 Rows:")
                print(df.head())

                print("\nTotal Rows:", len(df))

                dataframes.append(
                    {
                        "filename": file,
                        "data": df
                    }
                )

        return dataframes