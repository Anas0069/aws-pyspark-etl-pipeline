import os, sys
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SanityCheck") \
    .getOrCreate()

data = [("Anas", 24), ("Test", 30)]
columns = ["name", "age"]

df = spark.createDataFrame(data, columns)
df.show()

spark.stop()