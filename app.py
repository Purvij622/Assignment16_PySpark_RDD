from pyspark import SparkContext

sc = SparkContext("local", "EmployeeRDD")

data = sc.textFile("employee.csv")

header = data.first()

rdd = data.filter(lambda x: x != header)

# Sort by salary descending
sorted_emp = rdd.map(lambda x: x.split(",")) \
                .sortBy(lambda x: int(x[3]), ascending=False)

print("Employees Sorted By Salary")
for row in sorted_emp.collect():
    print(row)

# Department wise total salary
dept_salary = rdd.map(lambda x: x.split(",")) \
                 .map(lambda x: (x[2], int(x[3]))) \
                 .reduceByKey(lambda a, b: a + b)

print("\nDepartment Wise Salary Total")
for row in dept_salary.collect():
    print(row)

# Top 3 highest paid employees
top3 = sorted_emp.take(3)

with open("output.txt", "w") as f:
    for emp in top3:
        f.write(str(emp) + "\n")

print("\nTop 3 employees saved in output.txt")

sc.stop()