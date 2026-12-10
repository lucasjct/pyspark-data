from pyspark import SparkContext

## with map we are able to apply a function in RDD elements
sc = SparkContext("local", "ExampleRDD")

# filter just to return even
rdd = sc.parallelize([1, 2, 3, 4])
filter_rdd = rdd.map(lambda x: x % 2 == 0 )

print(filter_rdd.collect())