from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("orders.csv",  header=True, inferSchema=True)

df.createOrReplaceTempView("table")
result = spark.sql('SELECT * FROM table WHERE amount < 300')

result.show()