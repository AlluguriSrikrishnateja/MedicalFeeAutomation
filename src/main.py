from config_loader import ConfigLoader
from database import Database
from logger import Logger
from reader import Reader
from transformer import Transformer


def main():

    print("=" * 50)
    print(" Medical Fee ETL Automation ")
    print("=" * 50)

    logger = Logger().get_logger()

    logger.info("Application Started")

    loader = ConfigLoader()

    config = loader.load()

    logger.info("Configuration Loaded")

    print("\n✅ Configuration Loaded Successfully\n")

    print("Application Name :", config["application"]["name"])
    print("Version          :", config["application"]["version"])

    db = Database()

    connection = db.connect()

    if connection:

        logger.info("Database Connected Successfully")

        print("\n✅ Database Connected")

    else:

        logger.error("Database Connection Failed")

        print("\n❌ Database Connection Failed")

        return

    reader = Reader()

    files = reader.read_files()

    transformer = Transformer()

    for file in files:

        print("\nTransforming :", file["filename"])

        df = transformer.transform(file["data"])

        print("\nColumns After Transformation:")

        print(df.columns.tolist())

        print("\nFirst 5 Rows:")

        print(df.head())

    print("\n✅ Transformer Module Successful")


if __name__ == "__main__":
    main()