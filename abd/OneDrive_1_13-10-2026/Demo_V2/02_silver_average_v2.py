# Databricks notebook source
from pyspark.sql import functions as F
from pyspark.sql.window import Window

CATALOG = "student_marks"  
SCHEMA = "V2_students"

students = spark.table(f"{CATALOG}.{SCHEMA}.bronze_students")
marks = spark.table(f"{CATALOG}.{SCHEMA}.bronze_test_marks")

# Ignore null or non-numeric marks.
valid_marks = marks.filter(F.col("marks").isNotNull())

# Rank each student's marks, highest first.
rank_window = (
    Window
    .partitionBy("registration_number")
    .orderBy(F.col("marks").desc(), F.col("test_name").asc())
)

ranked_marks = valid_marks.withColumn(
    "mark_rank",
    F.row_number().over(rank_window)
)

# Keep at most the two highest marks for each student and sum them.
top_two_sums = (
    ranked_marks
    .filter(F.col("mark_rank") <= 2)
    .groupBy("registration_number")
    .agg(F.sum("marks").alias("top_two_sum"))
)

# Keep all students, including students with no test marks.
silver = (
    students
    .join(top_two_sums, "registration_number", "left")
    .withColumn(
        "average_marks",
        F.coalesce(F.col("top_two_sum"), F.lit(0.0)) / F.lit(2.0)
    )
    .drop("top_two_sum")
)

(
    silver.write
          .format("delta")
          .mode("overwrite")
          .saveAsTable(f"{CATALOG}.{SCHEMA}.silver_student_marks")
)

display(spark.table(f"{CATALOG}.{SCHEMA}.silver_student_marks"))