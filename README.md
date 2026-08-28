# ⚖️ Advanced BMI Calculator & Health Tracker
An **Advanced BMI Calculator Application** built using **Python, Tkinter, SQLite3, and Matplotlib**. This project is developed as part of the **Oasis Infobyte Python Programming Internship**.
---
## 📸 Application Screenshot & Preview

| Main UI Interface | Historical Analytics | Visual Trend Chart |
| :--- | :--- | :--- |
| *Color-Coded Assessment* | *SQLite Historical Logs* | *Matplotlib Progress Plot* |

---
## 🌟 Key Features
* **Modern & Clean GUI**: Built using Tkinter with styled frames, custom fonts, buttons, and color palettes.
* **Smart Validation**: Handles empty fields, non-numeric values, and out-of-bounds inputs.
* **Categorized Health Feedback**: Evaluates inputs into standard WHO BMI categories with dynamic color feedback:
  * 🔵 **Underweight**: `< 18.5`
  * 🟢 **Normal**: `18.5 – 24.9`
  * 🟠 **Overweight**: `25.0 – 29.9`
  * 🔴 **Obese**: `>= 30.0`
* **Data Persistence**: Saves historical entries with timestamps to a local `SQLite` database (`bmi_tracker.db`).
* **History Table View**: Displays past logs using `ttk.Treeview`.
* **Visual Progress Graph**: Generates progress line graphs using `Matplotlib` for user trend tracking.
---
## 📐 BMI Formula & Logic
The Body Mass Index (BMI) formula implemented is:
$$\text{BMI} = \frac{\text{Weight (kg)}}{\left(\text{Height (m)}\right)^2}$$
*(Note: Height entered in centimeters is automatically converted to meters: $\text{Height (m)} = \frac{\text{Height (cm)}}{100}$)*.
---
## 🛠️ Technologies Used
* **Python 3.x**: Primary Programming Language
* **Tkinter**: GUI Framework
* **SQLite3**: Database Persistence
* **Matplotlib**: Graphical Data Visualization
---
## 🚀 Setup & Execution Guide
### 1. Prerequisites
Ensure you have Python 3.8+ installed on your computer.
### 2. Installation
Clone or download the repository into a single folder:
```bash
git clone [https://github.com/your-username/Advanced-BMI-Calculator.git](https://github.com/your-username/Advanced-BMI-Calculator.git)
cd Advanced-BMI-Calculator