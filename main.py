'''
#1 
docker mysql 
dbeaver

cd /Users/daisukeyoshida/projects/python_practice/test_framework/management/tester
python3 -m venv venv
source venv/bin/activate
python3 main.py 
'''


# main.py
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QLineEdit, QPushButton, QHBoxLayout, QLabel
)
from PyQt5.QtCore import QTimer
import controller


class EmployeeTable(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Employee Salary Table")
        self.resize(800, 500)

        self.layout = QVBoxLayout(self)
        self.table = QTableWidget()
        self.layout.addWidget(self.table)

        self.setup_form()
        self.load_data()

        self.refresh_timer = QTimer()
        self.refresh_timer.timeout.connect(self.check_for_updates)
        self.refresh_timer.start(5000)  # every 5000 ms = 5 seconds
        self.last_data = []  # to compare with new DB data

    def setup_form(self):
        form = QHBoxLayout()
        self.first_name_input = QLineEdit(placeholderText="First Name")
        self.last_name_input = QLineEdit(placeholderText="Last Name")
        self.salary_input = QLineEdit(placeholderText="Salary")
        add_button = QPushButton("Add Employee")
        add_button.clicked.connect(self.add_employee)

        for label, widget in [("First Name:", self.first_name_input),
                              ("Last Name:", self.last_name_input),
                              ("Salary:", self.salary_input)]:
            form.addWidget(QLabel(label))
            form.addWidget(widget)
        form.addWidget(add_button)
        self.layout.addLayout(form)

    def load_data(self):
        columns, data = controller.get_all_employees()
        self.last_data = data
        self.update_table(columns, data)

    def add_employee(self):
        first_name = self.first_name_input.text()
        last_name = self.last_name_input.text()
        salary = self.salary_input.text()

        if first_name and last_name and salary:
            controller.add_employee(first_name, last_name, salary)
            self.load_data()
            self.first_name_input.clear()
            self.last_name_input.clear()
            self.salary_input.clear()
        else:
            print("Please fill in all fields.")

    def check_for_updates(self):
        columns, data = controller.get_all_employees()
        if data != self.last_data:
            self.last_data = data
            self.update_table(columns, data)

    def update_table(self, columns, data):
        self.table.setRowCount(len(data))
        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(columns)
        for row_idx, row_data in enumerate(data):
            for col_idx, value in enumerate(row_data):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EmployeeTable()
    window.show()
    sys.exit(app.exec_())  # Ensures clean exit on close