from pyspark import SparkContext, SparkConf
import time

# Configure Spark
conf = SparkConf().setAppName("MinMaxWordCount").setMaster("local[*]")
sc = SparkContext(conf=conf)

print("Starting Spark Min/Max Word Count...")
start_time = time.time()

# Read text files from HDFS
text = sc.textFile("file:///home/ubuntu/gutenberg_raw/*.txt")

# Perform word count
counts = text.flatMap(lambda line: line.split()) \
              .map(lambda word: (word.lower().strip('.,!?";:'), 1)) \
              .filter(lambda x: x[0] != '') \
              .reduceByKey(lambda a, b: a + b)

# Find min and max word counts
min_word = counts.min(key=lambda x: x[1])
max_word = counts.max(key=lambda x: x[1])

# Print results
print(f"MIN: {min_word[0]} -> {min_word[1]} occurrences")
print(f"MAX: {max_word[0]} -> {max_word[1]} occurrences")

# Save results
result_data = [
    f"MIN\t{min_word[0]}\t{min_word[1]}",
    f"MAX\t{max_word[0]}\t{max_word[1]}"
]
result_rdd = sc.parallelize(result_data)
result_rdd.saveAsTextFile("file:///home/ubuntu/output_spark_minmax")

end_time = time.time()
print(f"Min/Max analysis completed in {end_time - start_time:.2f} seconds")

sc.stop()