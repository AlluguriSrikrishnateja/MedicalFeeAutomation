# Medical Fee ETL Automation

## Project Overview

Medical Fee ETL Automation is a Python-based ETL (Extract, Transform, Load) application that automates the processing of quarterly Medical Fee Schedule Excel files.

The application reads Excel files, transforms the data into a standardized format, loads the data into a MySQL database using UPSERT logic, and automatically archives processed files.

---

## Features

- Read one or multiple Excel files from the input folder
- Transform data into database format
- Automatically detect RATE columns
- Insert new records into MySQL
- Update existing records using UPSERT
- Archive successfully processed files
- Move failed files to an error folder
- Generate execution summary
- One-click execution using RunAutomation.bat

---

## Technologies Used

- Python 3.13
- Pandas
- MySQL
- MySQL Connector
- JSON Configuration
- Logging
- Windows Batch Script

---

## Project Structure

```text
MedicalFeeAutomation
│
├── config
│   └── config.json
│
├── data
│   ├── input
│   ├── archive
│   └── error
│
├── logs
│
├── src
│   ├── config_loader.py
│   ├── database.py
│   ├── file_manager.py
│   ├── logger.py
│   ├── main.py
│   ├── reader.py
│   ├── transformer.py
│   └── upsert.py
│
├── RunAutomation.bat
├── requirements.txt
└── README.md
```

---

## ETL Workflow

```
Quarterly Excel Files
          │
          ▼
Reader
          │
          ▼
Transformer
          │
          ▼
MySQL UPSERT
          │
          ▼
Archive Processed Files
          │
          ▼
Execution Summary
```

---

## Database Table

The application loads data into:

```
procedure_fee_table
```

Main columns:

- YEAR
- HCPCS
- MOD
- EFF_DATE
- INDICATOR
- RATE
- SHORTDESC
- LONGDESC
- EXTENDEDLONGDESC
- SOURCE_FILE
- LOAD_DATE
- LAST_UPDATED

---

## How to Run

### Option 1

Double-click

```
RunAutomation.bat
```

### Option 2

Run from terminal

```bash
python src/main.py
```

---

## Sample Output

```
Medical Fee ETL Automation

Configuration Loaded Successfully

Database Connected Successfully

Reading File : CLFS 2024 Q2V1.xlsx

Rows Read : 2000

Processing : CLFS 2024 Q2V1.xlsx

Rows Processed : 2000

Database Updated Successfully

Archived : CLFS 2024 Q2V1.xlsx

Execution Summary

Files Processed : 1

Rows Read : 2000

Inserted : 0

Updated : 1988

Errors : 0
```

---

## Future Enhancements

- Automatic email notification
- Excel validation before processing
- Dashboard reporting
- Scheduler integration
- Support for additional file formats

---

## Author

Srikrishnateja Alluguri

Medical Fee ETL Automation Project