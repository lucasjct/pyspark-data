from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()


dataset = spark.read.json("arquivo.json").alias("table_test")

dataset.show()