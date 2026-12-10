from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("arquivo.csv",  header=True, inferSchema=True)

df.select("first_name", "age").show()