#RDD is a fundamental data structure of PySpark

from pyspark import SparkContext

# To be careful because if the list size is big we can face memmory leak issues. 

sc = SparkContext("local", "ExampleRDD")

rdd = sc.parallelize([1, 2, 3, 4])
collect = rdd.collect()

print(collect)

sc.stop()

# output: [1, 2, 3, 4]