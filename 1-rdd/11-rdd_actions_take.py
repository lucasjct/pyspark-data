from pyspark import SparkContext

sc = SparkContext("local", "ExampleRDD")

# filter just to return even
rdd = sc.parallelize([1,2,3,4,5])
take = rdd.take(2)

print(take)

# output: [1, 2] 
