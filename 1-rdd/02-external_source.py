from pyspark import SparkContext

sc = SparkContext("local", "ExemploRDD")

rdd = sc.textFile("./file.txt")

print(rdd.collect())
sc.stop()