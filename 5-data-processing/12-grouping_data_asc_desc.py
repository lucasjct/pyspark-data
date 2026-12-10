from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)


result_asc = df.orderBy(df["salary"].asc())
result_asc.show()

result_desc = df.orderBy(df["salary"].desc())
result_desc.show()