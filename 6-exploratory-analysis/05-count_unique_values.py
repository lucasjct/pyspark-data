from pyspark.sql import SparkSession

# Frequency analyses
spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

# count unique values inside a specifc column.
df_count = df.groupBy("salary").count().show()
