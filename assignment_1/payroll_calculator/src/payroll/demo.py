from decimal import Decimal

from payroll.models import Employee, EmployeeType
from payroll.processor import PayrollProcessor


def main():
    processor = PayrollProcessor()

    employees = [
        # ---------- FULL TIME ----------
        # High salary, all deductions
        (Employee(1, "Asha Sharma", EmployeeType.FULL_TIME, Decimal("6000"), True, True), None),

        # Mid salary, only health insurance
        (Employee(2, "Ravi Verma", EmployeeType.FULL_TIME, Decimal("2500"), False, False), None),

        # Low salary, retirement only
        (Employee(3, "Pooja Mehta", EmployeeType.FULL_TIME, Decimal("1800"), False, True), None),

        # Edge case: exactly 1000 (no tax)
        (Employee(4, "Amit Khanna", EmployeeType.FULL_TIME, Decimal("1000"), True, False), None),

        # ---------- PART TIME ----------
        # Normal hours, union member
        (Employee(5, "Neha Gupta", EmployeeType.PART_TIME, Decimal("25"), True, False), 80),

        # Exceeds hour cap (140 → capped to 120)
        (Employee(6, "Kunal Singh", EmployeeType.PART_TIME, Decimal("30"), False, True), 140),

        # Small hours, no deductions
        (Employee(7, "Ritu Malhotra", EmployeeType.PART_TIME, Decimal("20"), False, False), 40),

        # Exactly at hour cap
        (Employee(8, "Sahil Jain", EmployeeType.PART_TIME, Decimal("22.5"), True, True), 120),

        # ---------- CONTRACTOR ----------
        # Medium daily rate, short contract
        (Employee(9, "Mina Rao", EmployeeType.CONTRACTOR, Decimal("400"), False, False), 12),

        # Long contract, union + retirement
        (Employee(10, "Irfan Ali", EmployeeType.CONTRACTOR, Decimal("150"), True, True), 20),

        # High-pay contractor (tests >5000 tax slab)
        (Employee(11, "Rahul Nair", EmployeeType.CONTRACTOR, Decimal("600"), False, False), 15),

        # Small contractor engagement
        (Employee(12, "Anita Das", EmployeeType.CONTRACTOR, Decimal("200"), True, False), 5),
    ]


    result = processor.processMonthlyPayroll(employees)

    for slip in result.payslips:
        e = slip.employee
        print(f"\n--- PaySlip: {e.name} ({e.employeeType.value}) ---")
        print(f"Gross Pay: {slip.grossPay}")
        print(f"Tax: {slip.taxAmount}")
        print(f"Deductions: {slip.deductions}")
        print(f"Net Pay: {slip.netPay}")

    print("\n=== Payroll Totals ===")
    print(f"Total Gross: {result.totalGross}")
    print(f"Total Tax: {result.totalTax}")
    print(f"Total Deductions: {result.totalDeductions}")
    print(f"Total Net: {result.totalNet}")


if __name__ == "__main__":
    main()
