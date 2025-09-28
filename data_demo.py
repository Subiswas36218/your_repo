"""
data_demo.py
Demonstrates handling of different data formats, Python data structures,
execution time comparison, and Pandas CSV loading.
"""

import time
import json
import csv
import yaml
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
from typing import TypedDict
from collections import namedtuple
from dataclasses import dataclass
from pydantic import BaseModel


# -------------------------------
# 1. Generate Example User Data Files
# -------------------------------

users = [
    {"id": 1, "name": "Alice", "email": "alice@example.com", "age": 25},
    {"id": 2, "name": "Bob", "email": "bob@example.com", "age": 30},
]

def generate_files():
    # JSON
    with open("users.json", "w") as f:
        json.dump(users, f, indent=2)

    # CSV
    with open("users.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "email", "age"])
        writer.writeheader()
        writer.writerows(users)

    # YAML
    with open("users.yaml", "w") as f:
        yaml.dump(users, f)

    # XML
    root = ET.Element("users")
    for u in users:
        user_elem = ET.SubElement(root, "user")
        for key, value in u.items():
            child = ET.SubElement(user_elem, key)
            child.text = str(value)
    tree = ET.ElementTree(root)
    tree.write("users.xml")

    print("✅ Generated users.json, users.csv, users.yaml, users.xml")


# -------------------------------
# 2. User Structure in Python
# -------------------------------

class UserDict(TypedDict):
    id: int
    name: str
    email: str
    age: int


UserTuple = namedtuple("UserTuple", ["id", "name", "email", "age"])


@dataclass
class UserData:
    id: int
    name: str
    email: str
    age: int


class UserModel(BaseModel):
    id: int
    name: str
    email: str
    age: int


# -------------------------------
# 3. NumPy Array vs Python List
# -------------------------------

py_list = [1, 2, 3, 4, 5]
np_array = np.array([1, 2, 3, 4, 5])


# -------------------------------
# 4. Decorator for Execution Time
# -------------------------------

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} execution time: {end - start:.6f} seconds")
        return result
    return wrapper


# -------------------------------
# 5. Compare List vs NumPy Multiplication
# -------------------------------

@timer
def multiply_list(scalar, data):
    return [scalar * x for x in data]


@timer
def multiply_numpy(scalar, data):
    return scalar * data


# -------------------------------
# 6. Load CSV into Pandas DataFrame
# -------------------------------

def load_csv():
    print("\n--- Loading CSV into Pandas DataFrame ---")
    df = pd.read_csv("users.csv")
    print(df)


# -------------------------------
# Main Runner
# -------------------------------

if __name__ == "__main__":
    # Step 1: generate files
    generate_files()

    print("\n--- Python Data Structures ---")
    user1 = UserDict(id=1, name="Alice", email="alice@example.com", age=25)
    user2 = UserTuple(2, "Bob", "bob@example.com", 30)
    user3 = UserData(3, "Charlie", "charlie@example.com", 22)
    user4 = UserModel(id=4, name="Diana", email="diana@example.com", age=28)

    print("TypedDict:", user1)
    print("namedtuple:", user2)
    print("dataclass:", user3)
    print("Pydantic:", user4)

    print("\n--- NumPy Array vs Python List ---")
    print("Python list:", py_list)
    print("NumPy array:", np_array)

    print("\n--- Performance Comparison ---")
    data_list = list(range(1_000_00))   # 100k elements
    data_np = np.arange(1_000_00)
    multiply_list(5, data_list)
    multiply_numpy(5, data_np)

    load_csv()
