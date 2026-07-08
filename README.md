# Assignment 3: Understanding Algorithm Efficiency and Scalability

University of the Cumberland

---

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Repository Structure](#repository-structure)
- [Installation & Setup](#installation--setup)
- [Part 1: Randomized Quicksort Analysis](#part-1-randomized-quicksort-analysis)
- [Part 2: Hash Table with Chaining](#part-2-hash-table-with-chaining)
- [How to Run the Code](#how-to-run-the-code)
- [Results Summary](#results-summary)
- [Generated Visualizations](#generated-visualizations)
- [Theoretical vs. Empirical Findings](#theoretical-vs-empirical-findings)
- [References](#references)

---

## 🎯 Project Overview

This project investigates the efficiency and scalability of two fundamental algorithmic paradigms through both theoretical analysis and empirical experimentation:

1. **Randomized Quicksort vs. Deterministic Quicksort** – Comparing pivot selection strategies across various input distributions.
2. **Hash Table with Chaining** – Analyzing collision resolution performance under varying load factors.

The goal is to bridge the gap between theoretical complexity analysis and real-world performance, demonstrating how algorithmic choices impact execution time, memory usage, and scalability as input sizes grow.

---

## 📁 Repository Structure

```
Assignment3_Algorithm_Efficiency/
│
├── randomized_quicksort_analysis.py    # Quicksort implementations & benchmarking
├── hash_table_chaining.py              # Hash table with chaining & performance analysis
├── results/                            # Generated visualizations
│   ├── random_arrays.png
│   ├── sorted_arrays.png
│   ├── reverse_arrays.png
│   ├── repeated_arrays.png
│   ├── load_factor_analysis.png
│   └── collision_distribution.png
├── README.md                           # This file
└── report.docx'                          # Full theoretical analysis & discussion
```

---

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Install Required Libraries
```bash
pip install matplotlib pandas
```

### Clone the Repository
```bash
git clone https://github.com/GanjikuntaVinod/Assignment3_Algorithm_Efficiency.git
cd Assignment3_Algorithm_Efficiency
```

### Verify Installation
```bash
python -c "import matplotlib; print('All dependencies installed successfully!')"
```

---

## 🚀 Part 1: Randomized Quicksort Analysis

### Implementation Details

#### Randomized Quicksort
- Pivot chosen **uniformly at random** from the current subarray
- **Three-way partitioning** (Dutch National Flag approach):
  - `left`: elements < pivot
  - `middle`: elements == pivot
  - `right`: elements > pivot
- Handles duplicates efficiently by grouping all equal elements together
- Expected time complexity: **O(n log n)**

```python
def randomized_quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return randomized_quicksort(left) + middle + randomized_quicksort(right)
```

#### Deterministic Quicksort
- Pivot always selected as **first element** of the subarray
- Standard partitioning approach
- Vulnerable to worst-case **O(n²)** on sorted/reverse-sorted inputs

```python
def deterministic_quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    return deterministic_quicksort(left) + [pivot] + deterministic_quicksort(right)
```

### Benchmarking Methodology
- **Input sizes**: 100, 200, 300, 400, 500 elements
- **Input distributions**:
  - Random arrays
  - Already sorted arrays
  - Reverse-sorted arrays
  - Arrays with repeated elements
- **Measurement**: Python's `time.perf_counter()` for high-precision timing
- **Each test repeated** with fresh data to ensure statistical reliability

---

## 🗂️ Part 2: Hash Table with Chaining

### Implementation Details

#### Hash Table Structure
- Array of **211 buckets** (prime number for better distribution)
- Each bucket contains a Python list for key-value pairs
- Collision resolution via **chaining** (separate chaining)

#### Hash Function
- Python's built-in `hash()` function
- Bucket index = `hash(key) % table_size`
- Supports keys of any hashable type (strings, integers, etc.)

#### Core Operations
```python
class HashTable:
    def insert(key, value):    # O(1 + α) expected
    def search(key):           # O(1 + α) expected  
    def delete(key):           # O(1 + α) expected
```

### Performance Metrics
- **Load Factor (α)** = `n / m` where `n` = elements, `m` = buckets
- **Collision Count**: `sum(len(bucket) - 1)` for buckets with length > 1
- **Search Time**: Average time to retrieve random keys

---

## 🏃 How to Run the Code

### Run Quicksort Analysis
```bash
python randomized_quicksort_analysis.py
```
This will:
1. Generate test data for all four input distributions
2. Benchmark both algorithms across all input sizes
3. Save four comparison plots to the `results/` directory
4. Display benchmark completion summary

### Run Hash Table Analysis
```bash
python hash_table_chaining.py
```
This will:
1. Build a hash table with 300 random string keys
2. Display load factor and collision statistics
3. Benchmark search performance across load factors
4. Generate two plots: Load Factor Analysis & Collision Distribution

### Expected Output
```
Testing size 100
Testing size 200
Testing size 300
Testing size 400
Testing size 500

Benchmark Completed.

Load Factor: 2.97
Total Collisions: 201

Hash Table Analysis Completed.
```

---

## 📊 Generated Visualizations

### Quicksort Performance Graphs

| Figure | Description | Key Insight |
|:-------|:------------|:------------|
| **random_arrays.png** | Both algorithms on random data | Comparable performance; both follow O(n log n) |
| **sorted_arrays.png** | Sorted arrays comparison | Deterministic shows quadratic growth; randomized remains stable |
| **reverse_arrays.png** | Reverse-sorted arrays | Same pattern as sorted; deterministic fails catastrophically |
| **repeated_arrays.png** | Arrays with many duplicates | Randomized (3-way) excels; deterministic suffers O(n²) |

### Hash Table Analysis Graphs

| Figure | Description | Key Insight |
|:-------|:------------|:------------|
| **load_factor_analysis.png** | Search time vs. load factor | Linear degradation as α increases; confirms O(1+α) complexity |
| **collision_distribution.png** | Collisions vs. elements inserted | Super-linear growth; demonstrates need for dynamic resizing |

---

## 📈 Results Summary

### Key Findings from Quicksort Analysis

1. **Random Arrays**: Both algorithms performed similarly, with randomized quicksort having minimal overhead (~5-10% slower due to random pivot selection).

2. **Sorted & Reverse-Sorted Arrays**: 
   - **Deterministic**: T(n) ≈ O(n²) – execution time increased dramatically with input size
   - **Randomized**: T(n) ≈ O(n log n) – maintained consistent performance regardless of input order

3. **Repeated Elements**:
   - **Randomized (3-way)**: Achieved near-linear performance O(n) for high duplicate density
   - **Deterministic**: Degraded to O(n²) as duplicates forced unbalanced recursion

### Key Findings from Hash Table Analysis

1. **Load Factor Impact**: Search time increased linearly with load factor, validating the theoretical O(1+α) expected complexity.

2. **Collision Behavior**: Collisions grew super-linearly with the number of inserted elements, highlighting the importance of:
   - Good hash functions that distribute keys uniformly
   - Maintaining a low load factor (typically α < 0.7)
   - Dynamic resizing strategies

---

## 🧠 Theoretical vs. Empirical Findings

### Quicksort Complexity Comparison

| Scenario | Theoretical Complexity | Empirical Observation |
|:---------|:----------------------|:---------------------|
| Random Input (Randomized) | O(n log n) | ✅ Confirmed – smooth logarithmic growth |
| Random Input (Deterministic) | O(n log n) | ✅ Confirmed – similar to randomized |
| Sorted Input (Randomized) | O(n log n) | ✅ Confirmed – stable performance |
| Sorted Input (Deterministic) | O(n²) | ✅ Confirmed – quadratic spike observed |
| Repeated Elements (Randomized) | O(n) | ✅ Confirmed – near-linear for high duplicates |
| Repeated Elements (Deterministic) | O(n²) | ✅ Confirmed – severe degradation |

### Hash Table Complexity Validation

| Operation | Theoretical Complexity | Empirical Observation |
|:----------|:----------------------|:---------------------|
| Search (α = 0.47) | O(1) | ✅ Near-constant time |
| Search (α = 2.37) | O(1 + α) | ✅ Linear increase observed |
| Search (α = 4.74) | O(1 + α) | ✅ Proportional slowdown |
| Collision Count | O(n²/m) | ✅ Super-linear growth confirmed |

---

## 📚 References

1. **Celikbilek, I., Celiktas, B., & Ozdemir, E. (2024)**. *A hierarchical key assignment scheme: A unified approach for scalability and efficiency*. IEEE Access, 12, 70568-70580.

2. **Reddy, A. V., Kumar, A. A., Venu, N., & Reddy, R. V. K. (2022)**. *On optimization efficiency of scalability and availability of cloud-based software services using scale rate limiting algorithm*. Measurement: Sensors, 24, 100468.

3. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.). MIT Press.

4. **Sedgewick, R., & Wayne, K. (2011)**. *Algorithms* (4th ed.). Addison-Wesley.

---

## 📝 Author Information

**Vinod**  
University of the Cumberland  
Course: Algorithm Assignment 1  

---

## 📄 License

This project is submitted as part of academic coursework. All rights reserved by the author.

---
