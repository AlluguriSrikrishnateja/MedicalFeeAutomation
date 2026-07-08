import mysql.connector
from config_loader import ConfigLoader


class Database:

    def __init__(self):
        self.connection = None
        self.config = ConfigLoader().load()

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.config["database"]["host"],
                user=self.config["database"]["user"],
                password=self.config["database"]["password"],
                database=self.config["database"]["database"],
                port=self.config["database"]["port"]
            )

            print("✅ Database Connected Successfully")

            return self.connection

        except mysql.connector.Error as err:
            print("❌ Database Connection Failed")
            print(err)
            return None