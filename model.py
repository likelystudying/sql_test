# model.py
import mysql.connector
from db_config import config

def connect():
    return mysql.connector.connect(**config)

def fetch_all_employees():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Parks_and_Recreation.employee_salary")
    data = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    cursor.close()
    conn.close()
    return columns, data

def insert_employee(emp_id, first_name, last_name, salary):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Parks_and_Recreation.employee_salary (employee_id, first_name, last_name, salary)
        VALUES (%s, %s, %s, %s)
    """, (emp_id, first_name, last_name, salary))
    conn.commit()
    cursor.close()
    conn.close()


'''
if __name__ == "__main__":
   print(fetch_all_employees())


'''