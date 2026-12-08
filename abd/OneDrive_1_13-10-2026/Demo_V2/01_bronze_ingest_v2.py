# Databricks notebook source
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType, StructField, StringType, DoubleType
)

CATALOG = "student_marks"  
SCHEMA = "V2_students"
INPUT_DIR = "/Volumes/student_marks/V2_students/source_files"

def save_as_delta(df, table_name):
    (
        df.write
          .format("delta")
          .mode("overwrite")
          .saveAsTable(f"{CATALOG}.{SCHEMA}.{table_name}")
    )

# Read student information.
students = (
    spark.read
         .option("header", True)
         .option("inferSchema", False)
         .csv(f"{INPUT_DIR}/students.csv")
         .select(
             F.col("registration_number").cast("string"),
             F.col("name").cast("string"),
             F.col("email").cast("string"),
             F.col("phone_number").cast("string"),
             F.col("program").cast("string")
         )
)

save_as_delta(students, "bronze_students")

# Find all test CSV files currently in the input folder.
files = dbutils.fs.ls(INPUT_DIR)

test_files = [
    file_info
    for file_info in files
    if not file_info.isDir()
    and file_info.name.lower().startswith("test")
    and file_info.name.lower().endswith(".csv")
]

test_dataframes = []

# Read each test file and add its filename as the test name.
for file_info in test_files:
    test_name = file_info.name.rsplit(".", 1)[0]

    test_df = (
        spark.read
             .option("header", True)
             .option("inferSchema", False)
             .csv(file_info.path)
             .select(
                 F.col("registration_number").cast("string"),
                 F.lit(test_name).alias("test_name"),
                 F.col("marks").cast("double").alias("marks")
             )
    )

    test_dataframes.append(test_df)

# Combine all test files into one long-format DataFrame.
if test_dataframes:
    all_test_marks = test_dataframes[0]

    for test_df in test_dataframes[1:]:
        all_test_marks = all_test_marks.unionByName(test_df)
else:
    # Create an empty table with the correct columns if no test files exist yet.
    empty_schema = StructType([
        StructField("registration_number", StringType(), True),
        StructField("test_name", StringType(), True),
        StructField("marks", DoubleType(), True)
    ])

    all_test_marks = spark.createDataFrame([], empty_schema)

save_as_delta(all_test_marks, "bronze_test_marks")

print(f"Bronze tables created. Test files found: {len(test_files)}")