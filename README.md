# PySpark Data

A practical collection of PySpark examples for ingesting, transforming, and analyzing data. The scripts progress from RDD fundamentals to DataFrames, datasets, data processing, and exploratory analysis.

## Core Concepts

### RDD

A **Resilient Distributed Dataset (RDD)** is the original low-level Spark collection. Spark partitions an RDD across executors, distributes operations across those partitions, and can rebuild lost partitions using a recorded lineage of transformations.

RDDs are useful for row-oriented data and custom distributed logic, but DataFrames are usually easier and faster for structured data.

### DataFrame

A **DataFrame** is a distributed collection organized into named columns, similar to a table or a Pandas DataFrame. Spark understands the column types and can use the Catalyst optimizer to build and optimize an execution plan.

Use DataFrames for CSV, JSON, Parquet, SQL, filtering, joins, aggregations, and most data-processing workloads.

### Dataset

A **Dataset** combines DataFrame-like tabular operations with a strongly typed object interface. It is available in Scala and Java; in PySpark, the Dataset API is generally represented by DataFrames.

### SparkContext

`SparkContext` is the entry point to low-level Spark features and RDD operations. Modern PySpark applications often create a `SparkSession`, which includes Spark SQL and RDD functionality through its `sparkContext` property.

### SparkSession

`SparkSession` is the standard entry point for structured Spark programming. It creates and manages the application session and provides APIs for DataFrames and SQL.

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Example").getOrCreate()
```

### Partitions

A partition is a chunk of data processed by one task. Spark distributes partitions across executors. Too few partitions can leave workers idle; too many partitions can create excessive scheduling overhead.

### Transformations

A **transformation** creates a new distributed dataset from an existing one. Transformations are lazy: Spark records the operation but does not execute it until an action is called.

Examples include `map`, `filter`, `select`, `join`, `groupBy`, and `orderBy`.

### Actions

An **action** starts computation and returns a result or writes data. Examples include `collect`, `count`, `take`, `reduce`, `foreach`, and `write` operations.

### Lazy Evaluation

Spark builds a logical execution plan from transformations and only executes the plan when an action is triggered. Lazy evaluation lets the optimizer combine operations, reduce data movement, and avoid unnecessary work.

## Topics

### 1. RDD

Examples covering Resilient Distributed Datasets (RDDs), including partitions, distributed transformations, and distributed actions:

- Creating RDDs from local collections and external sources
- Converting data into RDDs
- Applying `map`, `filter`, `flatMap`, and `reduceByKey`
- Running actions such as `collect`, `count`, `reduce`, `take`, and `foreach`

[Explore the RDD examples](1-rdd)

### 2. DataFrames

Examples for loading and manipulating structured data:

- Reading CSV, JSON, and Parquet files
- Reading data through JDBC
- Converting RDDs to DataFrames
- Selecting, filtering, sorting, aggregating, and joining data
- Writing SQL queries over DataFrames

[Explore the DataFrame examples](2-data-frames)

### 3. Datasets

Examples for creating and working with typed dataset structures:

- Creating datasets
- Reading CSV and JSON data
- Selecting, filtering, and ordering records
- Performing aggregations

[Explore the Dataset examples](3-datasets)

### 4. Spark Concepts

Core Spark concepts and session configuration:

- `SparkContext`
- `SparkSession`
- Spark SQL
- Partition management

[Explore the Spark concepts](4-basic-concepts)

### 5. Data Processing

Practical transformations and cleaning operations:

- Filtering with simple values, logical operators, SQL, and functions
- Building complex expressions
- Selecting, renaming, adding, and removing columns
- Aggregating and grouping data
- Joining and unioning DataFrames
- Ordering and ranking records
- Handling inconsistencies, missing values, duplicates, and normalization

[Explore the data processing examples](5-data-processing)

### 6. Exploratory Analysis

Examples for understanding and evaluating datasets:

- Descriptive statistics
- Correlations
- Quantiles and outliers
- Unique value counts
- Data visualization with Matplotlib, Seaborn, and Plotly
- Correlation matrices and outlier detection
- Correlation analysis and hypothesis testing

[Explore exploratory analysis](6-exploratory-analysis)

[Explore data visualization](6.1-data-visualization)

[Explore correlation analysis](6.2-correlation-analysis)

[Explore sampling and hypothesis testing](6.3-samples_hypothesys_test)

## Repository Structure

```text
1-rdd/
2-data-frames/
3-datasets/
4-basic-concepts/
5-data-processing/
6-exploratory-analysis/
6.1-data-visualization/
6.2-correlation-analysis/
6.3-samples_hypothesys_test/
```

## Running an Example

Run a script from the repository root:

```bash
python 1-rdd/01-pyspark_test.py
```

Requirements will vary by example, but most scripts require:

- Python 3
- PySpark
- Java compatible with the installed Spark/PySpark version

Install PySpark when it is not already available:

```bash
pip install pyspark
```
