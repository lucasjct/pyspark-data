from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

df = spark.read.csv("data.csv", header=True, inferSchema=True)

# Add 1 to an existing column
df = df.drop("double_age")

df.show()