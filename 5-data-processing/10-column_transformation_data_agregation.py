from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)


# sum
df.agg({"salary": "sum"}).show()

# avarage
df.agg({"salary": "avg"}).show()

# count
df.agg({"salary": "count"}).show()

#min
df.agg({"salary": "min"}).show()

# max
df.agg({"salary": "max"}).show()
