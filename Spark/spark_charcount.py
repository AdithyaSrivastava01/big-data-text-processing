from pyspark import SparkContext, SparkConf
import time

# Configure Spark
conf = SparkConf().setAppName("CharCount").setMaster("local[*]")
sc = SparkContext(conf=conf)

print("Starting Spark Character Count...")
start_time = time.time()

# Read text files from HDFS
text = sc.textFile("file:///home/ubuntu/gutenberg_raw/*.txt")

# Perform character count (excluding newlines)
chars = text.flatMap(lambda line: [ch for ch in line if ch != '\n']) \
            .map(lambda ch: (ch, 1)) \
            .reduceByKey(lambda a, b: a + b)

# Save results to HDFS
chars.saveAsTextFile("hdfs://hadoop-master:8020/output_spark_charcount")

# Print timing information
end_time = time.time()
print(f"Character Count completed in {end_time - start_time:.2f} seconds")
print(f"Total unique characters: {chars.count()}")

# Show character frequency (sorted by frequency)
char_freq = chars.takeOrdered(20, key=lambda x: -x[1])
print("Top 20 most frequent characters:")
for char, count in char_freq:
    if char == ' ':
        print(f"[SPACE]: {count}")
    elif char == '\t':
        print(f"[TAB]: {count}")
    else:
        print(f"'{char}': {count}")

sc.stop()