from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()


dataset = spark.read.csv("arquivo.csv", header=True, inferSchema=True).alias("table_test")

dataset.select("last_name", "city").show()