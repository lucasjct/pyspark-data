from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df_1 = spark.read.csv("orders.csv",  header=True, inferSchema=True)
df_2 = spark.read.csv("user.csv",  header=True, inferSchema=True)


# To use the union operation the dataframe shold contains de same number of columns.
# Or we can use the select function to select the columns. 
df_union = df_1.union(df_2)

# selecting specific columns
df_select = df_1.select("user_id").union(df_2.select("user_id"))

df_select.show()