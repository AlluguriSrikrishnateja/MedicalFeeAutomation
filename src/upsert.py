import pandas as pd
from database import Database


class Upsert:

    def __init__(self):

        db = Database()
        self.connection = db.connect()
        self.cursor = self.connection.cursor()

        self.inserted = 0
        self.updated = 0
        self.errors = 0

    def save(self, df, source_file):

        query = """
        INSERT INTO procedure_fee_table
        (
            `YEAR`,
            `HCPCS`,
            `MOD`,
            `EFF_DATE`,
            `INDICATOR`,
            `RATE`,
            `SHORTDESC`,
            `LONGDESC`,
            `EXTENDEDLONGDESC`,
            `SOURCE_FILE`
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s,%s,%s
        )

        ON DUPLICATE KEY UPDATE

        `INDICATOR` = VALUES(`INDICATOR`),
        `RATE` = VALUES(`RATE`),
        `SHORTDESC` = VALUES(`SHORTDESC`),
        `LONGDESC` = VALUES(`LONGDESC`),
        `EXTENDEDLONGDESC` = VALUES(`EXTENDEDLONGDESC`),
        `SOURCE_FILE` = VALUES(`SOURCE_FILE`)
        """

        for _, row in df.iterrows():
          

            try:

                values = (

                    None if pd.isna(row["YEAR"]) else int(row["YEAR"]),
                    None if pd.isna(row["HCPCS"]) else str(row["HCPCS"]).strip(),
                    "" if pd.isna(row["MOD"]) else str(row["MOD"]).strip(),
                    None if pd.isna(row["EFF_DATE"]) else int(row["EFF_DATE"]),
                    None if pd.isna(row["INDICATOR"]) else str(row["INDICATOR"]).strip(),
                    None if pd.isna(row["RATE"]) else float(row["RATE"]),
                    None if pd.isna(row["SHORTDESC"]) else str(row["SHORTDESC"]).strip(),
                    None if pd.isna(row["LONGDESC"]) else str(row["LONGDESC"]).strip(),
                    None if pd.isna(row["EXTENDEDLONGDESC"]) else str(row["EXTENDEDLONGDESC"]).strip(),
                    source_file

                )

                self.cursor.execute(query, values)

                if self.cursor.rowcount == 1:

                    self.inserted += 1

                elif self.cursor.rowcount == 2:

                    self.updated += 1

            except Exception as e:

                self.errors += 1

                print(e)

        self.connection.commit()

    def summary(self):

        return {

            "inserted": self.inserted,
            "updated": self.updated,
            "errors": self.errors

        }

    def close(self):

        self.cursor.close()
        self.connection.close()