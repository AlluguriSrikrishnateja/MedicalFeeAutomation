from src.zip_manager import ZipManager


def main():

    manager = ZipManager()

    excel_files = manager.process()

    print("\nReturned Excel Files:\n")

    for file in excel_files:
        print(file)


if __name__ == "__main__":
    main()