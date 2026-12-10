from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rank
from pyspark.sql.window import Window

spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True)

# rank will create a ranking based on the performance column order by desc.
# it means that the high score will be the first one in the rank.

window_spec = Window.orderBy(
    col("performance_score").desc()
)
df_rank = df.withColumn('ranking', rank().over(window_spec))

df_rank.show()
