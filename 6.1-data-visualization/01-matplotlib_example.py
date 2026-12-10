import matplotlib.pyplot as plt
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

# bar chart
df.groupBy("age").count().toPandas().plot.bar(x="age", y="count")

# scatter chart
df.select("age", "salary").toPandas().plot.scatter(x="age", y="salary")

plt.show()



