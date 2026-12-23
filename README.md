# Fundamentals of AI and Data Analytics Lab

| Experiment | Python program | Console output | Data files |
| --- | --- | --- | --- |
| 1. Calculate grades from CSV records and combine them with API data | [Code](EX1/main.py) | [Results](EX1/output.txt) | [CSV](EX1/students.csv) · [JSON](EX1/student_results.json) |
| 2. Clean sales data and compare NumPy with a Python loop | [Code](EX2/main.py) | [Results](EX2/output.txt) | [CSV](EX2/sales.csv) |

## Run the experiments

Install the dependencies from the repository folder with Python 3.

```bash
python -m pip install -r requirements.txt
```

Open either EX1 or EX2 in a terminal and run `python main.py`. Each script recreates its data files in the current folder.

## Check your results

- **EX1** requires internet access to fetch sample users from [JSONPlaceholder](https://jsonplaceholder.typicode.com/users). The four sample averages are 90, 75, 65 and 55, giving grades A through D.
- **EX2** fills the missing quantity with the mean before removing a duplicate laptop row. Converting the quantity to an integer gives 18 monitors. Sales total 40,000 for accessories and 1,316,000 for electronics. Both calculation methods return the same six amounts.
