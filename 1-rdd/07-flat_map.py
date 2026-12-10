from pyspark import SparkContext

sc = SparkContext("local", "ExampleRDD")

# filter just to return even
rdd = sc.parallelize(["Olá", "Mundo", "PySpark"])
flat_maped_rdd = rdd.flatMap(lambda word: list(word) )

print(flat_maped_rdd.collect())

# output:
# ['O', 'l', 'á', 'M', 'u', 'n', 'd', 'o', 'P', 'y', 'S', 'p', 'a', 'r', 'k'] 