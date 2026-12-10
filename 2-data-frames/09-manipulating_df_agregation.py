from pyspark.sql import SparkSession
from pyspark.sql.functions import avg

# Agregation is used to apply operation like: sum, average, min, max, count. All this is possible 
# with grupy to specify the column.



# it is used to filter the table based in one or more columns.
spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("arquivo.csv",  header=True, inferSchema=True)

df.groupBy("last_name").agg(avg("age")).show()