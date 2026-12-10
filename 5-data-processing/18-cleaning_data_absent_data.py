from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data_with_null_value.csv",  header=True, inferSchema=True)

df.show()


# in this case we are droping columns with null values.
df_cleaned = df.dropna()
df_cleaned.show()


# in this case we are fill the null value by 0.
df_cleaned_fill = df.fillna(0)