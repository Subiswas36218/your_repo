# Data Demo Project

This project demonstrates various data formats, Python data structures, and performance comparisons.

## Features
1. **Data Formats**
   - JSON (`users.json`)
   - CSV (`users.csv`)
   - YAML (`users.yaml`)
   - XML (`users.xml`)
   - All generated automatically by `data_demo.py`

2. **Python Data Structures**
   - `TypedDict`
   - `namedtuple`
   - `dataclass`
   - `Pydantic`

3. **NumPy vs Python List**
   - Performance comparison for scalar-vector multiplication.

4. **Decorator**
   - Measures execution time of functions.

5. **Pandas Integration**
   - Loads the generated CSV into a Pandas DataFrame and prints it.

## How to Run
```bash
# Clone the repository
git clone <your_repo_link>
cd your_repo

# Install dependencies
pip install numpy pandas pydantic pyyaml

# Run the demo
python data_demo.py
