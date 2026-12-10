from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

df_filtered = df.filter("years_experience > 10 AND salary > 70000 AND gender = 'Female'")

df_filtered.show()
