from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

df_filtered = df.filter((col('years_experience') > 10) & (col('performance_score') > 90))

df_filtered.show()
