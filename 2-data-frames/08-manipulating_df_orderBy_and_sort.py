from pyspark.sql import SparkSession

# it is used to filter the table based in one or more columns.
spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("arquivo.csv",  header=True, inferSchema=True)

df.orderBy(df.age.desc()).show()

df.sort(df.age).show()