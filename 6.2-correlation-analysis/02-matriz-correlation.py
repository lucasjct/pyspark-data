from pyspark.sql import SparkSession
from pyspark.ml.stat import Correlation
from pyspark.ml.feature import VectorAssembler

spark = SparkSession.builder.getOrCreate()

df = spark.read.csv(
    "data.csv",
    header=True,
    inferSchema=True
)

columns = [
    "age",
    "experience_years",
    "salary",
    "performance_score",
    "hours_per_week",
    "projects_completed",
    "absence_days"
]

assembler = VectorAssembler(
    inputCols=columns,
    outputCol="features"
)

df_feature = assembler.transform(df)

correlation_matrix = Correlation.corr(
    df_feature,
    "features"
).head()[0]

print(correlation_matrix)