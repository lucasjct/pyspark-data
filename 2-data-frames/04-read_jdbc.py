from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.format("jdbc").options(url="https://localhost:3306/db", dbtable="tabela", user="user", password="password").load()

df.show()
