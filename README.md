# 🛡️ DEFENCE WARRIOR CLUB
### Discipline • Unity • Excellence

<p align="center">
  <img src="https://img.shields.io/badge/Project-Defence%20Warrior%20Club-1f4d2b?style=for-the-badge&logo=github&logoColor=white" />
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Data-CSV-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge" />
</p>

---

## 🎯 About The Project

**Defence Warrior Club Member Sorter** is a simple Python automation project designed to organize club membership records efficiently.

Managing member information manually can become time-consuming. This project simplifies the process by reading member details from a CSV file, sorting them according to their batch year, and generating a structured output file.

Built with Python's built-in CSV module, this project focuses on automation, data organization, and practical programming.

> "Discipline in action. Precision in execution."

## ⚔️ Key Features

- 📂 **CSV Data Processing** – Reads member records directly from CSV files.
- 📅 **Batch-wise Sorting** – Arranges members according to their batch year.
- 🔤 **Alphabetical Organization** – Sorts members alphabetically within each batch.
- 🛡️ **Data Validation** – Skips empty records and invalid batch years.
- ⚡ **Automated Output** – Generates a new CSV file containing sorted records.
- 📊 **Member Summary** – Displays the total number of members processed.
- 🚨 **Error Handling** – Handles missing files and invalid input formats.

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CSV Module | Reading and writing member data |
| Sys Module | Error handling and program termination |

No external Python libraries are required.

## 📁 Project Structure

```text
DEFENCEWARRIORCLUB_WORK/
│
├── member.csv          # Original member records
├── sort_member.py      # Main Python program
├── sample_output       # Example execution output
└── sorted_members.csv  # Generated sorted records
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/nalintiwari36-coder/DEFENCEWARRIORCLUB_WORK.git
```

### 2. Navigate to the Project

```bash
cd DEFENCEWARRIORCLUB_WORK
```

### 3. Run the Program

The current Python script expects the input file to be named `members.csv`.

Rename `member.csv` to `members.csv`, then execute:

```bash
python sort_member.py
```

### 4. Get Your Results

The program generates:

```text
sorted_members.csv
```

## 📊 Sample Input

**member.csv**

```csv
Name,Batch Year
Rohan Verma,2027
Ananya Sharma,2026
Kabir Mehta,2028
Priya Nair,2026
Aarav Gupta,2027
```

## 🏆 Sample Output

```text
Sorted Club Members List:
--------------------------------------
Batch      | Member Name
--------------------------------------
2026       | Ananya Sharma
2026       | Priya Nair
2027       | Aarav Gupta
2027       | Rohan Verma
2028       | Kabir Mehta
--------------------------------------
Total members processed: 5

Saved sorted list to 'sorted_members.csv'.
```

## 🧠 What I Learned

Through this project, I explored:

- Working with CSV files in Python.
- Using dictionaries and lists for data management.
- Implementing custom sorting with lambda functions.
- Handling exceptions and invalid data.
- Automating repetitive data organization tasks.

## 🔮 Future Improvements

- [ ] Add a graphical user interface (GUI).
- [ ] Support multiple club batches and categories.
- [ ] Generate automatic membership reports.
- [ ] Add member search functionality.
- [ ] Introduce duplicate-member detection.
- [ ] Export organized records into Excel and PDF.

## 👨‍💻 Developer

**Nalin Tiwari**

GitHub: [@nalintiwari36-coder](https://github.com/nalintiwari36-coder)

---

<p align="center">
  <b>🛡️ DEFENCE WARRIOR CLUB 🛡️</b>
  <br/>
  <i>Building discipline. Organizing excellence. Moving forward together.</i>
</p>

<p align="center">
  ⭐ If you find this project interesting, consider giving the repository a star!
</p>
