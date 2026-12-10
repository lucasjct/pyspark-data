from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data_with_null_value.csv",  header=True, inferSchema=True)

# this is a professional way to handle with data transformation.
# create a function and apply the spark method inside the function. 

def clean_data(df):
    return (
        df
        .filter(col("age").between(0, 100))
        .dropDuplicates()
        .fillna({"performance_score": 0})
        .withColumn(
            "performance_score",
            when(col("performance_score") < 0, 0)
            .otherwise(col("performance_score"))
        )
    )


df_cleaned = clean_data(df)
df_cleaned.show()