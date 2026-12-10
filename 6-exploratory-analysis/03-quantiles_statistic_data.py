from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

df_quantile = df.select("salary").approxQuantile("salary", [0.50, 0.9, 0.95], 0.01)

print(df_quantile)