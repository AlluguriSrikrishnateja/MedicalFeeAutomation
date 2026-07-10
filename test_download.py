from src.download_manager import DownloadManager


def main():

    manager = DownloadManager()

    zip_files = manager.download_all(
        [2024, 2025, 2026]
    )

    print("\nDownloaded Files:\n")

    for file in zip_files:

        print(file)


if __name__ == "__main__":
    main()