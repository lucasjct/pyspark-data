from pyspark.sql import SparkSession
from pyspark.sql.functions import corr


spark = SparkSession.builder.getOrCreate()
df = spark.read.csv("data.csv",  header=True, inferSchema=True) 

#  correlation is a statistic resource to describe the relation between two variables.
#  The correlation is calculated through Pearson correlation. The value can be between 1 and -1.
#  If the value is close to 1, we have a "strong positive correlation". If close to 0, we have
#  a nule or weak correlation. Close to -1 means strong negative correlation. 

# ps. correlation is not necessarily a cause and effect relation. 

df.show()

def correlation(column_1, column_2):
    correlation = df.select(corr(column_1, column_2)).first()[0]
    print(f'{column_1} and {column_2}: {correlation}') 

correlation("age", "experience_years")
correlation("salary", "experience_years")
correlation("salary", "hours_per_week")
correlation("projects_completed", "hours_per_week")