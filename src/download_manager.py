import os
import re
import requests
from bs4 import BeautifulSoup


class DownloadManager:

    def __init__(self):

        self.cms_url = (
            "https://www.cms.gov/medicare/payment/fee-schedules/"
            "clinical-laboratory-fee-schedule-clfs/files"
        )

        self.download_folder = "data/downloads"

    # ---------------------------------------------------
    # Connect to CMS Files Page
    # ---------------------------------------------------

    def connect(self):

        try:

            print("\nConnecting to CMS Website...")

            response = requests.get(
                self.cms_url,
                timeout=30
            )

            response.raise_for_status()

            print("✅ Connected Successfully")
            print("Status Code :", response.status_code)

            return response.text

        except Exception as e:

            print("❌ Connection Failed")
            print(e)

            return None

    # ---------------------------------------------------
    # Get All Available Releases
    # ---------------------------------------------------

    def get_available_files(self):

        html = self.connect()

        if html is None:
            return []

        soup = BeautifulSoup(html, "html.parser")

        releases = []

        print("\n===================================")
        print(" Available CMS Releases ")
        print("===================================\n")

        count = 1

        for link in soup.find_all("a", href=True):

            text = link.get_text(strip=True)

            if "CLABQ" in text.upper():

                href = link["href"]

                if href.startswith("/"):
                    href = "https://www.cms.gov" + href

                releases.append({
                    "name": text,
                    "url": href
                })

                print(f"{count}. {text}")

                count += 1

        print("\n===================================")
        print(f"Total Releases Found : {len(releases)}")
        print("===================================\n")

        return releases

    # ---------------------------------------------------
    # Get Release URL
    # ---------------------------------------------------

    def get_release_url(self, release_name):

        releases = self.get_available_files()

        for release in releases:

            if release["name"].upper() == release_name.upper():

                return release["url"]

        return None

    # ---------------------------------------------------
    # Get Release Page HTML
    # ---------------------------------------------------

    def get_release_page(self, release_name):

        url = self.get_release_url(release_name)

        if url is None:

            print("❌ Release not found")

            return None

        print(f"\nOpening Release Page : {release_name}")

        try:

            response = requests.get(
                url,
                timeout=30
            )

            response.raise_for_status()

            print("✅ Release Page Loaded")
            print("Status Code :", response.status_code)

            return response.text

        except Exception as e:

            print("❌ Failed to open Release Page")
            print(e)

            return None

    # ---------------------------------------------------
    # Download ZIP File
    # ---------------------------------------------------

    def download_zip(self, zip_url):

        try:

            if not os.path.exists(self.download_folder):
                os.makedirs(self.download_folder)

            filename = zip_url.split("/")[-1]

            filepath = os.path.join(
                self.download_folder,
                filename
            )

            print("\n===================================")
            print(" Downloading ZIP ")
            print("===================================\n")

            print("URL :", zip_url)

            response = requests.get(
                zip_url,
                stream=True,
                timeout=60
            )

            response.raise_for_status()

            with open(filepath, "wb") as file:

                for chunk in response.iter_content(chunk_size=8192):

                    if chunk:
                        file.write(chunk)

            print("\n✅ ZIP Downloaded Successfully")
            print("Saved To :", filepath)

            return filepath

        except Exception as e:

            print("\n❌ ZIP Download Failed")
            print(e)

            return None
    
        # ---------------------------------------------------
    # Filter Releases
    # ---------------------------------------------------

    def filter_releases(self, releases, years):

        latest = {}

        for release in releases:

            name = release["name"].upper()

            match = re.match(
                r"(\d{2})CLABQ(\d)(V(\d+))?$",
                name
            )

            if not match:
                continue

            year = 2000 + int(match.group(1))

            if year not in years:
                continue

            quarter = match.group(2)

            version = int(match.group(4)) if match.group(4) else 1

            key = f"{year}-Q{quarter}"

            if (
                key not in latest or
                version > latest[key]["version"]
            ):

                latest[key] = {
                    "version": version,
                    "release": release
                }

        selected = []

        for item in latest.values():

            selected.append(item["release"])

        selected.sort(
            key=lambda x: x["name"]
        )

        return selected

    # ---------------------------------------------------
    # Build ZIP URL
    # ---------------------------------------------------

    def build_zip_url(self, release_name):

        return (
            "https://www.cms.gov/files/zip/"
            + release_name.lower()
            + ".zip"
        )

    # ---------------------------------------------------
    # Download All Releases
    # ---------------------------------------------------

    def download_all(self, years):

        releases = self.get_available_files()

        releases = self.filter_releases(
            releases,
            years
        )

        downloaded = []

        print("\n===================================")
        print(" Downloading CMS Releases ")
        print("===================================\n")

        for release in releases:

            print("Release :", release["name"])

            zip_url = self.build_zip_url(
                release["name"]
            )

            path = self.download_zip(
                zip_url
            )

            if path:

                downloaded.append(path)

        print("\n===================================")
        print(" Download Summary ")
        print("===================================")

        print("ZIP Files Downloaded :", len(downloaded))

        return downloaded