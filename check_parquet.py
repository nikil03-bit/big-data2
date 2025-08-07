from pyspark.sql import SparkSession

spark = SparkSession.builder \
	.appName("CheckParquet")
	.getOrCreate()

df = spark.read.parquet("/home/nikhil/Data/transform/stage2/master_table/")
sf.show(5)
print(f"Row count: {df.count()}")
