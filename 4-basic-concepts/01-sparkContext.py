from pyspark import SparkContext

# sparkContext is the main interface to handle with Spark cluster
# Is the responsable to manage the connection with the cluser and create a lot of
# operation such as: rdd

sc = SparkContext(appName="app", master="local[*]")
