from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()


dataset = spark.read.csv("arquivo.csv", header=True, inferSchema=True).alias("table_test")

dataset.filter(dataset["city"] == "Campinas").show()