from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

df_filtered = df.filter((df['years_experience'] > 8) & (df["performance_score"] > 90))

df_filtered.show()
