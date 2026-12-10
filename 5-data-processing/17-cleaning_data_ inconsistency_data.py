from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data_with_null_value.csv",  header=True, inferSchema=True)

df.show()

df_cleaned = df.fillna(0)
df_cleaned.show()