# Assignment 1 – Payroll Calculator

This program calculates monthly payroll for employees based on their type
(FULL_TIME, PART_TIME, CONTRACTOR). It applies progressive tax brackets and
deducts applicable benefits such as health insurance, retirement contribution,
and union dues. All monetary values are rounded to two decimal places.

---

## How to Run

### 1. Setup
From the `payroll_calculator` directory:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install pytest
```
### 2. Run Tests
Run unit tests to verify all payroll calculations:

```powershell
pytest
```
### 3. Run Demo
Run the demo to generate sample payslips for multiple employees:

```powershell
$env:PYTHONPATH = "src"
python -m payroll.demo
```