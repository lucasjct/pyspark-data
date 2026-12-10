from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data_with_null_value.csv",  header=True, inferSchema=True)

def remove_dupllicated(df):
    return(
        df.dropDuplicates()
        .dropna()
    )

df_no_duplicate = remove_dupllicated(df)

df_no_duplicate.show()
