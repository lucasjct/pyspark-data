#RDD is a fundamental data structure of PySpark

from pyspark import SparkContext

sc = SparkContext("local", "ExampleRDD")

rdd1 = sc.parallelize([1, 2, 3, 4])
rdd2 = rdd1.map(lambda x: x *2 )

print(rdd2.collect())

sc.stop()