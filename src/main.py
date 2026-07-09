from importlib.resources import files
import time

from openpyxl import reader

from config_loader import ConfigLoader
from database import Database
from logger import Logger
from reader import Reader
from transformer import Transformer
from upsert import Upsert
from file_manager import FileManager
import upsert


def main():

    start_time = time.time()

    print("=" * 50)
    print(" Medical Fee ETL Automation ")
    print("=" * 50)

    # Logger
    logger = Logger().get_logger()
    logger.info("Application Started")

    # Load Configuration
    loader = ConfigLoader()
    config = loader.load()

    logger.info("Configuration Loaded")

    print("\n✅ Configuration Loaded Successfully\n")
    print("Application Name :", config["application"]["name"])
    print("Version          :", config["application"]["version"])

    # Database Connection
    db = Database()
    connection = db.connect()

    if connection:
        logger.info("Database Connected Successfully")
        print("\n✅ Database Connected Successfully")
    else:
        logger.error("Database Connection Failed")
        print("\n❌ Database Connection Failed")
        return

    # Initialize Modules
    reader = Reader()
    transformer = Transformer()
    upsert = Upsert()
    file_manager = FileManager()

    # Read Files
    # Read Files
    files = reader.read_files()
    
    if len(files) == 0:

        print("\n📂 No files found in data/input")
        print("\nNothing to process.")

        upsert.close()
        return
    total_rows = 0

    # Process Each File
    for file in files:

        print("\n------------------------------------")
        print("Processing :", file["filename"])
        print("------------------------------------")

        try:

            df = transformer.transform(file["data"])

            rows = len(df)
            total_rows += rows

            print("Rows Processed :", rows)

            # Save into Database
            upsert.save(
                df,
                file["filename"]
            )
            print("✅ Database Updated Successfully")

            # Archive the file
            file_manager.archive_file(
                file["filename"]
            )

        except Exception as e:

            logger.error(str(e))

            print("\n❌ ERROR :", e)

            # Move file to error folder
            file_manager.move_to_error(
                file["filename"]
            )

            # Continue with next file
            continue

    # Summary
    # Summary
    summary = upsert.summary()

    upsert.close()

    execution_time = round(time.time() - start_time, 2)

    print("\n" + "=" * 50)
    print(" Medical Fee ETL Automation Summary ")
    print("=" * 50)

    print(f"Files Processed : {len(files)}")
    print(f"Rows Read       : {total_rows}")
    print(f"Inserted        : {summary['inserted']}")
    print(f"Updated         : {summary['updated']}")
    print(f"Errors          : {summary['errors']}")
    print(f"Execution Time  : {execution_time} Seconds")

    print("=" * 50)
    print(" Automation Completed Successfully ")
    print("=" * 50)
    


if __name__ == "__main__":
    main()