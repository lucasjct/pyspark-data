from pyspark.ml.feature import StandardScaler
from pyspark.sql import SparkSession

# this topic involves machine learning. 
# to apply spark function, before we need to convert the columns in vectors.
# but following the book, here we just snow the function. 


spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data_with_null_value.csv",  header=True, inferSchema=True)


scaler = StandardScaler(inputCol='performance_score',
                        outputCol='performance_score_standardized')
scaler_model = scaler.fit(df)

df_transformed = scaler_model.transform(df)

df_transformed.show()