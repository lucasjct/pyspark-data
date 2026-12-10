from pyspark.sql import SparkSession
from pyspark.sql.functions import udf
from pyspark.sql.types import IntegerType

spark = SparkSession.builder.getOrCreate()

df = spark.read.csv("data.csv", header=True, inferSchema=True)

# Add 1 to an existing column
df = df.withColumn("double_age", df["age"] + 1)

def add_column(x):
    return x * 2

udf_function = udf(add_column, IntegerType())

df = df.withColumn("double_age", udf_function(df["age"]))

df.show()