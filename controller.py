
#view = gui  = main
#model = db interface
#controller = process


# controller.py
from model import fetch_all_employees, insert_employee

import model

def get_all_employees():
    return model.fetch_all_employees()

def add_employee(first_name, last_name, salary):
    columns, data = model.fetch_all_employees()
    max_id = max((row[0] for row in data), default=0)
    next_id = max_id + 1
    model.insert_employee(next_id, first_name, last_name, salary)