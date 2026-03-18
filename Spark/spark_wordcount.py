from pyspark import SparkContext, SparkConf
import time

# Configure Spark
conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
sc = SparkContext(conf=conf)

print("Starting Spark Word Count...")
start_time = time.time()

# Read text files from HDFS
text = sc.textFile("file:///home/ubuntu/gutenberg_raw/*.txt")

# Perform word count
counts = text.flatMap(lambda line: line.split()) \
              .map(lambda word: (word.lower().strip('.,!?";:'), 1)) \
              .filter(lambda x: x[0] != '') \
              .reduceByKey(lambda a, b: a + b)

# Save results to HDFS
counts.saveAsTextFile("hdfs://hadoop-master:8020/output_spark_wordcount")

# Print timing information
end_time = time.time()
print(f"Word Count completed in {end_time - start_time:.2f} seconds")
print(f"Total unique words: {counts.count()}")

# Show top 10 most frequent words
top_words = counts.takeOrdered(10, key=lambda x: -x[1])
print("Top 10 most frequent words:")
for word, count in top_words:
    print(f"{word}: {count}")

sc.stop()