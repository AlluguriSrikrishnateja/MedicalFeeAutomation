import os
import pandas as pd


class Reader:

    def __init__(self):

        self.input_folder = "data/input"

    def read_files(self):

        files_data = []

        for filename in os.listdir(self.input_folder):

            if filename.endswith(".xlsx"):

                filepath = os.path.join(self.input_folder, filename)

                print(f"\nReading File : {filename}")

                # Read Excel using Row 5 as the header
                df = pd.read_excel(filepath, header=4)

                print(f"Rows Read : {len(df)}")

                files_data.append({

                    "filename": filename,
                    "data": df

                })

        return files_data