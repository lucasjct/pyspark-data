from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

df_corr = df.select("salary", "years_experience").corr("salary", "years_experience")


print(df_corr)