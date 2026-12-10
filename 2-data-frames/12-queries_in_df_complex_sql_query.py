from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("orders.csv",  header=True, inferSchema=True)

df.createOrReplaceTempView("table")
result = spark.sql('SELECT order_id, AVG(amount) FROM table GROUP BY order_id')

result.show()