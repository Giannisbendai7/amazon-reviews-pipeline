print("ETL STARTED")

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("test").getOrCreate()

df = spark.createDataFrame([(1, "ok")], ["id", "text"])

df.show()

print("DONE")