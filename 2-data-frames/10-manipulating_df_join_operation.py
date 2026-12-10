from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
df1 = spark.read.csv("orders.csv",  header=True, inferSchema=True)
df2 = spark.read.csv("customers.csv",  header=True, inferSchema=True)

orders = df1.count()
customers = df2.count()


print(f'Number for orders: {orders} and number for customers {customers} .')

# join operation with "inner"
df1.join(df2, df1.customer_id == df2.customer_id, "inner").show()

# join operation with "left"
df1.join(df2, df1.customer_id == df2.customer_id, "left").show()