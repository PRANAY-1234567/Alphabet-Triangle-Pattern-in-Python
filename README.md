# Alphabet Triangle Pattern in Python

## 📌 Overview

This project is a simple Python program that prints the English alphabets (**A–Z**) in a **triangular pattern**.

The program uses nested logic with row and column counters to display alphabets in increasing rows. The first row contains **1** letter, the second row contains **2** letters, the third row contains **3** letters, and so on until all 26 uppercase alphabets are printed.

This project is perfect for beginners learning loops, ASCII character conversion, and pattern programming in Python.

---

## 🚀 Features

* Prints uppercase alphabets from **A** to **Z**
* Displays alphabets in a triangular pattern
* Uses `chr()` for ASCII-to-character conversion
* Implements row and column counting logic
* Beginner-friendly and easy to understand

---

## 🛠️ Technologies Used

* Python 3

---

## 📂 Project Structure

```text
├── alphabet_triangle.py
└── README.md
```

---

## 💻 Source Code

```python
r = 1
c = 0

for i in range(65, 91):
    print(chr(i), end=" ")
    c += 1

    if r == c:
        print()
        r += 1
        c = 0

print()
```

---

## ▶️ How to Run

### Clone the Repository

```bash
git clone https://github.com/your-username/python-alphabet-triangle.git
cd python-alphabet-triangle
```

### Run the Program

```bash
python alphabet_triangle.py
```

---

## 📋 Sample Output

```text
A
B C
D E F
G H I J
K L M N O
P Q R S T U
V W X Y Z
```

---

## 🧠 Concepts Covered

* `for` Loop
* ASCII Character Conversion
* `chr()` Function
* Pattern Programming
* Row and Column Logic
* Console Output Formatting

---

## 🔍 How It Works

1. Initialize:

   * `r = 1` (number of characters to print per row)
   * `c = 0` (current character count in the row)
2. Loop through ASCII values **65 to 90** (`A` to `Z`).
3. Convert each ASCII value into its corresponding character using `chr()`.
4. Print each character and increment the column counter.
5. When the number of printed characters equals the current row size:

   * Move to the next line.
   * Increase the row size by one.
   * Reset the column counter.
6. Continue until all alphabets are printed.

---

## 🔤 ASCII Values Used

| ASCII | Character |
| ----: | :-------: |
|    65 |     A     |
|    66 |     B     |
|    67 |     C     |
|   ... |    ...    |
|    90 |     Z     |

---

## ⏱️ Complexity Analysis

| Operation        | Complexity                                                      |
| ---------------- | --------------------------------------------------------------- |
| Time Complexity  | **O(26)** *(effectively O(1) since the alphabet size is fixed)* |
| Space Complexity | **O(1)**                                                        |

---

## 🔮 Future Improvements

* Print lowercase alphabet patterns
* Generate reverse alphabet triangles
* Create pyramid and diamond alphabet patterns
* Allow the user to choose the ending alphabet
* Generate number and mixed character patterns

---

## 🎯 Learning Outcomes

After completing this project, you will understand:

* How nested pattern logic works
* ASCII to character conversion using `chr()`
* Managing rows and columns in pattern programs
* Using counters effectively in loops
* Writing clean and readable Python code

---

## 👨‍💻 Author

**Pranay Jadhao**

Electronics & Telecommunication Engineer

Aspiring Software Engineer | Python | Java | SQL | Data Analytics

---

## 📄 License

This project is open-source and available for educational and learning purposes.

<img width="497" height="844" alt="image" src="https://github.com/user-attachments/assets/12f81ecb-0e35-4d1e-b334-6dca5730bf51" />
