from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)


result_asc = df.orderBy(df["salary"].asc())
result_asc.show()

# the first column selected has priority to be ordered than the other columns.
# e.g below, the df will be ordered by salary first. 
result_column_ordering = df.orderBy("salary", df["performance_score"].desc())
result_column_ordering.show()
