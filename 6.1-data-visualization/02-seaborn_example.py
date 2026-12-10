import matplotlib.pyplot as plt
import seaborn as sns
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

df = spark.read.csv("data.csv",  header=True, inferSchema=True)
sns.lineplot(data=df.toPandas(), x="age", y="salary")

df.groupBy("city").count().toPandas().plot.pie(y="count",
    labels=df.select("city").distinct().toPandas()["city"])

sns.histplot(data=df.toPandas(), x="salary")

sns.barplot(data=df.toPandas(), x="age", y="salary")

plt.show()