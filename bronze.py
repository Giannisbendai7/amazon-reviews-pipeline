def load_bronze(spark):
    return spark.read.csv(
        r"data/raw/amazon_reviews_multilingual_US_v1_00.tsv",
        sep="\t",
        header=True,
        inferSchema=True
    )