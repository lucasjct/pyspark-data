from pyspark.sql import SparkSession
import pyspark.sql.functions as F 


# IQR - The interquartile range (IQR) is the difference between the 75th 
# percentile (Q₃) and the 25th percentile (Q₁), measuring the statistical 
# spread of the middle 50% of a dataset
# outliers means distant values of the rest of the all data.
# and they can distor the analysis and results.
spark = SparkSession.builder.getOrCreate()

df = spark.read.csv(
    "data.csv",
    header=True,
    inferSchema=True
)

def outliers_iqr(column):
    q1 = df.approxQuantile(column, [0.25], 0.01)[0]
    q3 = df.approxQuantile(column, [0.75], 0.01)[0]

    iqr = q3 - q1

    lower_threshold = q1 - 1.5 * iqr
    upper_threshold = q3 + 1.5 * iqr

    df_outliers = df.filter(
        (F.col(column) < lower_threshold) |
        (F.col(column) > upper_threshold)
    )

    print(f"Q1: {q1}")
    print(f"Q3: {q3}")
    print(f"IQR: {iqr}")
    print(f"Lower threshold: {lower_threshold}")
    print(f"Upper threshold: {upper_threshold}")

    print("Outliers:")
    df_outliers.show()


outliers_iqr("experience_years")