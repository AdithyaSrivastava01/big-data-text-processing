# Hadoop & Spark Text Analytics

Text processing pipelines implemented in both **Hadoop MapReduce** and **Apache Spark** for large-scale corpus analysis. Includes word count, character frequency, and min/max word frequency — run against the [Project Gutenberg](https://www.gutenberg.org/) dataset.

## Jobs

| Job | Hadoop MapReduce | Apache Spark |
|---|---|---|
| Word Count | `wordcount_mapper.py` + `wordcount_reducer.py` | `spark_wordcount.py` |
| Character Count | `char_mapper.py` + `char_reducer.py` | `spark_charcount.py` |
| Min/Max Word Frequency | `wordcount_mapper.py` + `minmax_reducer.py` | `spark_minmax.py` |

## Project Structure

```
.
├── Hadoop/
│   ├── char_mapper.py        # Emits (char, 1) for every character
│   ├── char_reducer.py       # Aggregates character counts
│   ├── wordcount_mapper.py   # Tokenizes lines into lowercase words
│   ├── wordcount_reducer.py  # Aggregates word counts
│   └── minmax_reducer.py     # Finds min/max frequency word from word count output
└── Spark/
    ├── spark_wordcount.py    # Word count using RDD transformations
    ├── spark_charcount.py    # Character frequency using RDD transformations
    └── spark_minmax.py       # Min/max word frequency using RDD
```

## Requirements

- Python 3.8+
- Hadoop 3.x (for MapReduce jobs)
- Apache Spark 3.x with PySpark

## Usage

### Hadoop MapReduce

Place input `.txt` files in HDFS before running.

**Word Count**
```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -mapper wordcount_mapper.py \
  -reducer wordcount_reducer.py \
  -input /input/*.txt \
  -output /output/wordcount
```

**Character Count**
```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -mapper char_mapper.py \
  -reducer char_reducer.py \
  -input /input/*.txt \
  -output /output/charcount
```

**Min/Max Word Frequency** (pipe word count output into minmax reducer)
```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -mapper wordcount_mapper.py \
  -reducer minmax_reducer.py \
  -input /input/*.txt \
  -output /output/minmax
```

### Apache Spark

Update the input/output paths in each script as needed, then run:

```bash
spark-submit Spark/spark_wordcount.py
spark-submit Spark/spark_charcount.py
spark-submit Spark/spark_minmax.py
```

## Dataset

Jobs are configured to read from a local Gutenberg corpus (`/home/ubuntu/gutenberg_raw/*.txt`). Update the `sc.textFile(...)` path in each Spark script or the `-input` flag in Hadoop commands to point to your own dataset.
