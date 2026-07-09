import mysql.connector
from config_loader import ConfigLoader


class Database:

    def __init__(self):
        self.connection = None
        self.config = ConfigLoader().load()

    def connect(self):

        if self.connection is not None and self.connection.is_connected():
            return self.connection

        try:

            self.connection = mysql.connector.connect(
                host=self.config["database"]["host"],
                user=self.config["database"]["user"],
                password=self.config["database"]["password"],
                database=self.config["database"]["database"],
                port=self.config["database"]["port"]
            )

            return self.connection

        except mysql.connector.Error as err:

            print("❌ Database Connection Failed")
            print(err)

            return None