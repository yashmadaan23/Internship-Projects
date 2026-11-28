# Task 2 - Data Cleaning and Preparation

## Project Overview

This project focuses on cleaning and preparing the Global Superstore dataset using Python and Pandas.

The dataset was loaded into Google Colab and analyzed to identify missing values, duplicate records, and data type issues.

## Objectives

- Identify and handle missing values
- Check and remove duplicate rows
- Handle columns with excessive missing values
- Convert date columns into proper datetime format
- Export the cleaned dataset as a new CSV file

## Tools Used

- Python
- Pandas
- Google Colab

## Data Cleaning Steps

1. Loaded the Global Superstore dataset using Pandas.
2. Checked the structure and data types using `df.info()`.
3. Checked missing values using `df.isnull().sum()`.
4. Checked duplicate records using `df.duplicated().sum()`.
5. Removed the `Postal Code` column due to excessive missing values.
6. Converted `Order Date` and `Ship Date` into datetime format.
7. Performed a final verification of missing values and duplicates.
8. Exported the cleaned dataset as `Global_Superstore_Cleaned.csv`.

## Final Dataset

- Rows: 1000
- Columns: 23
- Missing values: 0
- Duplicate rows: 0

## Files

- `Task_2_Data_Cleaning.ipynb` - Python notebook containing the complete data cleaning process.
- `Global_Superstore_Cleaned.csv` - Final cleaned dataset.

## Conclusion

The Global Superstore dataset was successfully cleaned and prepared for further analysis. The final dataset contains no missing values or duplicate rows after the cleaning process.
