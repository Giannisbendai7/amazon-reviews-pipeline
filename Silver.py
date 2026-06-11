def clean_silver(df):
    return (
        df.dropna()
          .dropDuplicates()
    )