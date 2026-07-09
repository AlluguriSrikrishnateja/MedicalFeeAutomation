import os
import shutil


class FileManager:

    def __init__(self):

        self.input_folder = "data/input"
        self.archive_folder = "data/archive"
        self.error_folder = "data/error"

    def archive_file(self, filename):

        source = os.path.join(self.input_folder, filename)
        destination = os.path.join(self.archive_folder, filename)

        if not os.path.exists(self.archive_folder):
            os.makedirs(self.archive_folder)

        if os.path.exists(source):

            shutil.move(source, destination)

            print(f"\n✅ Archived : {filename}")

    def move_to_error(self, filename):

        source = os.path.join(self.input_folder, filename)
        destination = os.path.join(self.error_folder, filename)

        if not os.path.exists(self.error_folder):
            os.makedirs(self.error_folder)

        if os.path.exists(source):

            shutil.move(source, destination)

            print(f"\n❌ Moved To Error Folder : {filename}")