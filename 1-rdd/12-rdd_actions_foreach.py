from pyspark import SparkContext

sc = SparkContext("local", "ExampleRDD")

# filter just to return even
rdd = sc.parallelize([1,2,3,4,5])


def print_element(element):
    print(element)


rdd.foreach(print_element)
# output: 1 2 3 4 5
