import os
import shutil
import zipfile


class ZipManager:

    def __init__(self):

        self.download_folder = "data/downloads"
        self.extract_folder = "data/extracted"
        self.input_folder = "data/input"

    # --------------------------------------------------
    # Extract All ZIP Files
    # --------------------------------------------------

    def extract_all(self):

        extracted = []

        if not os.path.exists(self.download_folder):

            print("❌ Download folder not found.")

            return extracted

        if not os.path.exists(self.extract_folder):

            os.makedirs(self.extract_folder)

        zip_files = [

            file for file in os.listdir(self.download_folder)

            if file.lower().endswith(".zip")

        ]

        if len(zip_files) == 0:

            print("\nNo ZIP files found.")

            return extracted

        print("\n===================================")
        print(" Extracting ZIP Files ")
        print("===================================\n")

        for file in zip_files:

            zip_path = os.path.join(

                self.download_folder,

                file

            )

            try:

                print("Extracting :", file)

                with zipfile.ZipFile(zip_path, "r") as zip_ref:

                    zip_ref.extractall(self.extract_folder)

                extracted.append(zip_path)

                print("✅ Success")

            except Exception as e:

                print("❌ Failed :", file)

                print(e)

        return extracted

    # --------------------------------------------------
    # Find ALL Excel Files
    # --------------------------------------------------

    def find_all_excels(self):

        excel_files = []

        print("\nSearching for Excel Files...\n")

        for root, dirs, files in os.walk(self.extract_folder):

            for file in files:

                if file.lower().endswith(".xlsx"):

                    path = os.path.join(root, file)

                    excel_files.append(path)

                    print("✅", file)

        print("\nTotal Excel Files Found :", len(excel_files))

        return excel_files

    # --------------------------------------------------
    # Move ALL Excel Files
    # --------------------------------------------------

    def move_all_excels(self, excel_files):

        moved = []

        if not os.path.exists(self.input_folder):

            os.makedirs(self.input_folder)

        print("\n===================================")
        print(" Moving Excel Files ")
        print("===================================\n")

        for excel in excel_files:

            try:

                destination = os.path.join(

                    self.input_folder,

                    os.path.basename(excel)

                )

                shutil.copy2(

                    excel,

                    destination

                )

                moved.append(destination)

                print("✅", os.path.basename(excel))

            except Exception as e:

                print("❌ Failed :", excel)

                print(e)

        print("\nTotal Excel Files Copied :", len(moved))

        return moved

    # --------------------------------------------------
    # Complete ZIP Processing
    # --------------------------------------------------

    def process(self):

        self.extract_all()

        excels = self.find_all_excels()

        return self.move_all_excels(excels)