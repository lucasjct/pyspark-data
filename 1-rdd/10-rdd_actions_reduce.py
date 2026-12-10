from pyspark import SparkContext

## with map we are able to apply a function in RDD elements
sc = SparkContext("local", "ExampleRDD")

# filter just to return even
rdd = sc.parallelize([1,2,3,4,5])
sum_result = rdd.reduce(lambda x,y: x + y )

print(sum_result)

# output: 15 
