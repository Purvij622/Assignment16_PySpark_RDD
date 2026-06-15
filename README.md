# Assignment 16 - PySpark RDD Project

## Description

This project reads employee data using PySpark RDD and performs:

1. Sort employees by salary in descending order
2. Calculate department-wise salary totals
3. Find top 3 highest paid employees
4. Save top 3 employees to output.txt

## Build Docker Image

```bash
docker build -t pyspark-rdd-app .
```

## Run Docker Container

```bash
docker run pyspark-rdd-app
```

## Files

* employee.csv
* app.py
* output.txt
* Dockerfile
* requirements.txt
* README.md
