print("FILE STARTED")

from pyspark.sql import SparkSession
print("SPARK IMPORT OK")

def main():
    print("MAIN STARTED")

    spark = SparkSession.builder.appName("Amazon ETL").getOrCreate()
    print("SPARK SESSION OK")

    df = spark.createDataFrame([(1, "test")], ["id", "text"])
    print("DATA CREATED")

    df.show()

    print("DONE")

if __name__ == "__main__":
    main()