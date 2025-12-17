from __future__ import annotations

from decimal import Decimal
from typing import Dict, List, Tuple

from payroll.models import Employee, EmployeeType, PaySlip, PayrollResult, money


class PayrollProcessor:
    MAX_PART_TIME_HOURS = 120

    def calculateGrossPay(self, employee: Employee, hoursOrDays: int | None) -> Decimal:
        """
        Calculates gross pay based on employee type.
        For FULL_TIME, hoursOrDays is ignored.
        For PART_TIME and CONTRACTOR, hoursOrDays must be provided.
        """
        if employee.employeeType == EmployeeType.FULL_TIME:
            return money(employee.payRate)

        if hoursOrDays is None:
            raise ValueError("hoursOrDays is required for PART_TIME and CONTRACTOR employees.")

        if hoursOrDays < 0:
            raise ValueError("hoursOrDays cannot be negative.")

        if employee.employeeType == EmployeeType.PART_TIME:
            hours = min(hoursOrDays, self.MAX_PART_TIME_HOURS)
            return money(employee.payRate * Decimal(hours))

        if employee.employeeType == EmployeeType.CONTRACTOR:
            days = hoursOrDays
            return money(employee.payRate * Decimal(days))

        raise ValueError(f"Unsupported employee type: {employee.employeeType}")

    def calculateTax(self, grossPay: Decimal) -> Decimal:
        """
        Progressive tax brackets:
        0% on first $1000
        10% on $1001-$3000 (next $2000)
        20% on $3001-$5000 (next $2000)
        30% above $5000
        """
        g = money(grossPay)
        tax = Decimal("0.00")

        if g <= Decimal("1000"):
            return money(tax)

        # 10% bracket: 1000 to 3000
        second = min(g, Decimal("3000")) - Decimal("1000")
        tax += second * Decimal("0.10")

        if g <= Decimal("3000"):
            return money(tax)

        # 20% bracket: 3000 to 5000
        third = min(g, Decimal("5000")) - Decimal("3000")
        tax += third * Decimal("0.20")

        if g <= Decimal("5000"):
            return money(tax)

        # 30% bracket: above 5000
        fourth = g - Decimal("5000")
        tax += fourth * Decimal("0.30")

        return money(tax)

    def calculateDeductions(self, employee: Employee, grossPay: Decimal) -> Dict[str, Decimal]:
        """
        Deductions rules:
        - health insurance: $150 flat (FULL_TIME only)
        - retirement: 5% of gross (optional flag per employee)
        - union dues: $50 flat if union member
        """
        g = money(grossPay)
        deductions: Dict[str, Decimal] = {}

        if employee.employeeType == EmployeeType.FULL_TIME:
            deductions["health_insurance"] = money("150")

        if employee.hasRetirement:
            deductions["retirement"] = money(g * Decimal("0.05"))

        if employee.isUnionMember:
            deductions["union_dues"] = money("50")

        return deductions

    def generatePaySlip(self, employee: Employee, hoursOrDays: int | None = None) -> PaySlip:
        """
        Generates a PaySlip with gross pay, tax, deductions, and net pay.
        """
        gross = self.calculateGrossPay(employee, hoursOrDays)
        tax = self.calculateTax(gross)
        deductions = self.calculateDeductions(employee, gross)
        total_deductions = money(sum(deductions.values(), start=Decimal("0.00")))
        net = money(gross - tax - total_deductions)

        return PaySlip(
            employee=employee,
            grossPay=gross,
            taxAmount=tax,
            deductions=deductions,
            netPay=net,
        )

    def processMonthlyPayroll(self, employeeList: List[Tuple[Employee, int | None]]) -> PayrollResult:
        """
        Processes a list of (Employee, hoursOrDays) and returns payroll summary totals.
        """
        payslips = [self.generatePaySlip(emp, amt) for emp, amt in employeeList]

        totalGross = money(sum((p.grossPay for p in payslips), start=Decimal("0.00")))
        totalTax = money(sum((p.taxAmount for p in payslips), start=Decimal("0.00")))
        totalDeductions = money(
            sum((sum(p.deductions.values(), start=Decimal("0.00")) for p in payslips), start=Decimal("0.00"))
        )
        totalNet = money(sum((p.netPay for p in payslips), start=Decimal("0.00")))

        return PayrollResult(
            payslips=payslips,
            totalGross=totalGross,
            totalTax=totalTax,
            totalDeductions=totalDeductions,
            totalNet=totalNet,
        )
