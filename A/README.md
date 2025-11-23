# Student Gradebook CLI — README

A command-line application for managing student courses, calculating GPA, and storing information in a persistent JSON file.

---

## 1. **Project Overview**

This project implements a Python-based **Student Gradebook CLI** that allows users to:
- Add new courses  
- Update existing courses  
- Delete courses  
- View all stored courses in a formatted table  
- Compute **Overall GPA**  
- Compute **Semester GPA**  
- Store all data persistently in `gradebook.json`  
- Load data automatically on startup  

The project demonstrates usage of:
- Python dictionaries & lists  
- File handling (read/write JSON)  
- CLI interaction  
- Basic validation logic  
- Modular functions  

---

## 2. **Objectives**

The main objectives of the project include:
1. Build a functional CLI application using Python.  
2. Practice input validation and error handling with `try/except`.  
3. Use persistent storage to save data between sessions.  
4. Apply GPA calculation formulas using weighted averages.  
5. Provide a clean, structured, user-friendly terminal interface.  

---

## 3. **Features**

### ✓ Add a Course  
- Enter course code, name, semester, credits, score  
- Prevent duplicate course codes  
- Validate input for number ranges and empty fields  

### ✓ Update a Course  
- Modify only specific fields  
- Leave a field empty to keep old value  
- Validate new values  

### ✓ Delete a Course  
- Remove course by code  
- Error message if course not found  

### ✓ View Gradebook  
- Displays all stored courses in a table  
- Column formatting for readability  

### ✓ GPA Overall  
- Computes weighted GPA using:  
  ```
  GPA = Σ(score × credits) / Σ(credits)
  ```  

### ✓ GPA by Semester  
- Filters courses by semester  
- Computes GPA only for matched courses  

### ✓ Persistent Storage  
- Data stored in `gradebook.json`  
- Auto-loads at startup  

---

## 4. **How to Run**

### Requirements:
- Python 3.x

### Run:
```
python gradebook.py
```

A menu will appear with 7 options.

---

## 5. **File Structure**

```
project-folder/
│
├── gradebook.py        # Main program
├── gradebook.json      # Saved data (auto generated)
└── README.md           # Documentation
```

---

## 6. **Testing Examples**

### Example 1 — Adding a Course
Input:
```
Course code: CSC101
Course name: Programming
Credits: 3
Semester: Fall 2023
Score: 85
```
Result:
```
Course added successfully.
```

---

### Example 2 — GPA Overall
Stored courses:
| Code | Credits | Score |
|------|---------|--------|
| CSC101 | 3 | 85 |
| MTH201 | 4 | 92 |

GPA:
```
GPA = (85×3 + 92×4) / (3+4) = 89.57
```

---

### Example 3 — GPA by Semester
Input:
```
Semester: fall 2023
```
Output:
```
GPA for fall 2023: 85.33
```

---

## 7. **Known Issues & Limitations**
- Only supports JSON storage (no CSV version yet).  
- Semester string must match consistently (case-insensitive).  
- No sorting features (by credits/name).  

---

## 8. **Author**
Student Gradebook CLI Project — Python Coursework  
