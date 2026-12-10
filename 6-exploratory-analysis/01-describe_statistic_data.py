from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

df.describe().show()

# the output will be data information such as: count, mean, stddev, min, max, higu, medium. 

# we can use describe for only one column. E.g:

df.select("performance_score").describe().show()