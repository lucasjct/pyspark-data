import pyspark.sql.functions as sf
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

mean_value = df.select(sf.avg("salary")).first()[0]
stddev_value = df.select(sf.stddev("salary")).first()[0]
lower_threshold = mean_value - 2 * stddev_value
upper_threshold = mean_value + 2 * stddev_value
df_filtered = df.filter(
    sf.col("salary").between(lower_threshold, upper_threshold)
    )

print(mean_value)
print(stddev_value)
df_filtered.show()
df.show()