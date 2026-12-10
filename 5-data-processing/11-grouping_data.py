from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)


result = df.groupBy("gender","city").agg({"performance_score": "sum", "salary": "avg"})

result.show()