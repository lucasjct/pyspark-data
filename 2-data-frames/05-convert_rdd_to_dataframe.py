from pyspark import SparkContext

## with map we are able to apply a function in RDD elements
sc = SparkContext("local", "ExampleRDD")

# filter just to return even
rdd = sc.parallelize([("Eletronicos",100),("Vestuário", 50),("Eletronicos", 70),("Vestuário", 40)])
df = rdd.toDF(["devide", "price"])
df.show()