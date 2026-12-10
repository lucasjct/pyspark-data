from pyspark.sql import SparkSession

# SparkSession was introduced in 2.0 version.
# It has combined SparkContext, HiveContext and SQLContext in just only one interface.
# SparkeSession make easy to manipulate structured data with datadrames and SparkSQL.

spark = SparkSession.builder.appName("meuApp") \
    .master("local[*]") \
    .getOrCreate()



## with map we are able to apply a function in RDD elements

rdd = spark.parallelize([1, 2, 3, 4])
mapped_rdd = rdd.map(lambda x: x *2 )

print(mapped_rdd.collect())

spark.stop()