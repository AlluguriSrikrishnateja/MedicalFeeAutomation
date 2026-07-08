# Medical Fee ETL Automation

## Version
1.0

## Description
This project automates the processing of quarterly Medical Fee Schedule CSV files.

The system will:
- Read quarterly CSV files from an input folder.
- Validate the data.
- Insert new records into MySQL.
- Update existing records if changes are detected.
- Generate execution logs.
- Archive processed files.
- Support one-click execution.

## Technology Stack
- Python
- MySQL
- Pandas
- MySQL Connector
- Git