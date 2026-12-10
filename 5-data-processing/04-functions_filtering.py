from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

# functions available: startswith(), endswith(), contains(), like()
df_filtered = df.filter(col('name').startswith('A'))

df_filtered.show()
