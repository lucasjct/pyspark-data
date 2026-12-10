import plotly.express as px
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()


df = spark.read.csv("data.csv",  header=True, inferSchema=True)

fig = px.scatter(df.toPandas(), x="age", y="salary")

fig.show()
