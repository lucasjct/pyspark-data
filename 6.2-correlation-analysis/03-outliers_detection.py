from pyspark.sql import SparkSession
from pyspark.sql.functions import stddev, avg, col


# outliers means distant values of the rest of the all data.
# and they can distor the analysis and results.
spark = SparkSession.builder.getOrCreate()

df = spark.read.csv(
    "data.csv",
    header=True,
    inferSchema=True
)

def outliers(colum):
    mean_value = df.select(avg(colum)).first()[0]
    stddev_value = df.select(stddev(colum)).first()[0]

    lower_threshold = mean_value -2 * stddev_value
    upper_threshold = mean_value +2 * stddev_value

    df_outliers = df.filter(
            (col(colum) < lower_threshold) |
            (col(colum) > upper_threshold)
            ).select(colum)

    df_outliers.show()

outliers("age")