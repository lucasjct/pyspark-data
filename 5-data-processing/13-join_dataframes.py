from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df_1 = spark.read.csv("orders.csv",  header=True, inferSchema=True)
df_2 = spark.read.csv("user.csv",  header=True, inferSchema=True)

# To be able apply join operation, the columns should exist in both DataFrames

# inner
df_joined = df_1.join(df_2, on="user_id", how="inner").show()

# left
df_joined = df_1.join(df_2, on="user_id", how="left").show()

# right
df_joined = df_1.join(df_2, on="user_id", how="right").show()

# full
df_joined = df_1.join(df_2, on="user_id", how="full").show()


# selecting columns with join
# selecting specific columns
df_select = df_1.select("user_id", "total").join(df_2.select("user_id","total"), on="user_id", how="inner")

df_select.show()