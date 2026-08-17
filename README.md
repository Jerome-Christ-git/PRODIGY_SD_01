# Temperature Conversion Program

## Prodigy InfoTech — Software Development Internship

**Task:** Task 01 — Temperature Conversion Program
**Intern:** Jerome Christopher J
**Internship:** Software Development Internship
**Organization:** Prodigy InfoTech
**Technology:** Python

---

## 📌 Project Overview

This project is a command-line based Temperature Conversion Program developed as part of the Prodigy InfoTech Software Development Internship.

The application allows users to convert temperatures between:

* Celsius
* Fahrenheit
* Kelvin

The program provides a simple menu-driven interface and includes input validation and error handling.

---

## 🎯 Objective

The objective of this task is to develop a Python program that accepts a temperature value from the user and converts it between different temperature units.

The program supports:

* Celsius to Fahrenheit and Kelvin
* Fahrenheit to Celsius and Kelvin
* Kelvin to Celsius and Fahrenheit

---

## ✨ Features

* Menu-driven command-line interface
* Celsius temperature conversion
* Fahrenheit temperature conversion
* Kelvin temperature conversion
* Input validation
* Invalid input handling
* Kelvin absolute-zero validation
* Continuous conversion until the user chooses Exit
* Formatted conversion results
* Modular Python functions

---

## 🔄 Conversion Formulas

### Celsius to Fahrenheit

```text
°F = (°C × 9/5) + 32
```

### Celsius to Kelvin

```text
K = °C + 273.15
```

### Fahrenheit to Celsius

```text
°C = (°F - 32) × 5/9
```

### Fahrenheit to Kelvin

```text
K = (°F - 32) × 5/9 + 273.15
```

### Kelvin to Celsius

```text
°C = K - 273.15
```

### Kelvin to Fahrenheit

```text
°F = (K - 273.15) × 9/5 + 32
```

---

## 🛠️ Technologies Used

* Python 3
* Python functions
* Conditional statements
* Loops
* Exception handling
* Command-line interface

---

## 📂 Project Structure

```text
Task-01-Temperature-Converter/
│
├── temperature_converter.py
├── README.md
└── screenshots/
    ├── main-menu.png
    ├── celsius-conversion.png
    └── validation-test.png
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project directory

```bash
cd Task-01-Temperature-Converter
```

### 3. Run the Python program

```bash
python temperature_converter.py
```

---

## 💻 Example

### Celsius Conversion

```text
========================================
       TEMPERATURE CONVERTER
========================================
1. Celsius
2. Fahrenheit
3. Kelvin
4. Exit

Enter your choice (1-4): 1
Enter the temperature: 100

----------------------------------------
100.00 °C = 212.00 °F
100.00 °C = 373.15 K
----------------------------------------
```

### Fahrenheit Conversion

```text
Enter your choice (1-4): 2
Enter the temperature: 32

----------------------------------------
32.00 °F = 0.00 °C
32.00 °F = 273.15 K
----------------------------------------
```

### Kelvin Conversion

```text
Enter your choice (1-4): 3
Enter the temperature: 273.15

----------------------------------------
273.15 K = 0.00 °C
273.15 K = 32.00 °F
----------------------------------------
```

---

## 🧪 Input Validation

The program handles invalid user input.

For example, if the user enters:

```text
abc
```

the program displays:

```text
Invalid input. Please enter a numeric temperature.
```

The program also prevents negative Kelvin values because Kelvin temperatures cannot be below absolute zero.

---

## 📚 What I Learned

Through this project, I practiced:

* Python function design
* User input handling
* Conditional logic
* Loops
* Exception handling
* Mathematical calculations
* Input validation
* Building a command-line application
* Organizing a software development project

---

## 👨‍💻 Author

**Jerome Christopher J**

Software Development Intern
Prodigy InfoTech — 2026

---

## 📌 Internship Task

This project was developed as part of the **Prodigy InfoTech Software Development Internship — Task 01**.
