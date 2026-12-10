from pyspark.sql import SparkSession

# SparkSession was introduced in 2.0 version.
# It has combined SparkContext, HiveContext and SQLContext in just only one interface.
# SparkeSession make easy to manipulate structured data with datadrames and SparkSQL.

spark = SparkSession.builder.appName("meuApp") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv("dados.csv", header=True, inferSchema=True)
df.createOrReplaceTempView("dados")
result = spark.sql("SELECT * FROM dados WHERE club == 'Ponte Preta'")
result.show()