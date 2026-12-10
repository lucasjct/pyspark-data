from pyspark.sql import SparkSession

# data partition is a way to split a long data source in a small part according with
# columns that you will need. It make the data processing more eficient. 

spark = SparkSession.builder.appName("meuApp") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv("dados.csv", header=True, inferSchema=True)

df_partition = df.repartition(4,"Club")

df_partition.show()

print(df_partition.rdd.getNumPartitions())