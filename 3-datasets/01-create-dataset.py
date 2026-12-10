from pyspark.sql import SparkSession

## with map we are able to apply a function in RDD elements
spark = SparkSession.builder.getOrCreate()

rdd = spark.sparkContext.parallelize([(1, "Alice"),(2, "Bob"),(3, "Charlie")])
dataset = spark.createDataFrame(rdd, ['id','name'])


dataset.show()