#RDD is a fundamental data structure of PySpark

from pyspark import SparkContext

sc = SparkContext("local", "ExampleRDD")

rdd = sc.parallelize([1, 2, 3, 4])
count = rdd.count()

print(count)

sc.stop()

# output: 4