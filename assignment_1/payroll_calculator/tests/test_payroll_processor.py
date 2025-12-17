from decimal import Decimal

import pytest

from payroll.models import Employee, EmployeeType, money
from payroll.processor import PayrollProcessor


@pytest.fixture()
def processor():
    return PayrollProcessor()


def test_full_time_gross_no_hours_needed(processor):
    e = Employee(id=1, name="A", employeeType=EmployeeType.FULL_TIME, payRate=Decimal("4000"))
    assert processor.calculateGrossPay(e, None) == money("4000")


def test_part_time_hours_capped(processor):
    e = Employee(id=2, name="B", employeeType=EmployeeType.PART_TIME, payRate=Decimal("20"))
    # Requested 200 hours but cap is 120 => gross = 2400
    assert processor.calculateGrossPay(e, 200) == money("2400")


def test_contractor_days(processor):
    e = Employee(id=3, name="C", employeeType=EmployeeType.CONTRACTOR, payRate=Decimal("300"))
    assert processor.calculateGrossPay(e, 10) == money("3000")


@pytest.mark.parametrize(
    "gross,expected_tax",
    [
        ("900", "0.00"),
        ("1000", "0.00"),
        ("1001", "0.10"),
        ("3000", "200.00"),
        ("3001", "200.20"),
        ("5000", "600.00"),
        ("5500", "750.00"),
    ],
)
def test_tax_brackets(processor, gross, expected_tax):
    assert processor.calculateTax(Decimal(gross)) == money(expected_tax)


def test_deductions_full_time_all(processor):
    e = Employee(
        id=4,
        name="D",
        employeeType=EmployeeType.FULL_TIME,
        payRate=Decimal("4000"),
        isUnionMember=True,
        hasRetirement=True,
    )
    d = processor.calculateDeductions(e, Decimal("4000"))
    assert d["health_insurance"] == money("150")
    assert d["union_dues"] == money("50")
    assert d["retirement"] == money("200")  # 5% of 4000


def test_generate_payslip_precision(processor):
    e = Employee(
        id=5,
        name="E",
        employeeType=EmployeeType.PART_TIME,
        payRate=Decimal("19.995"),
        isUnionMember=True,
        hasRetirement=True,
    )
    slip = processor.generatePaySlip(e, 10)  # gross = 199.95
    assert slip.grossPay == money("199.95")
    assert slip.taxAmount == money("0")
    assert slip.deductions["retirement"] == money("10.00")  # 9.9975 -> 10.00
    assert slip.deductions["union_dues"] == money("50.00")
    assert slip.netPay == money("139.95")


def test_process_monthly_payroll_totals(processor):
    employees = [
        (Employee(1, "FT1", EmployeeType.FULL_TIME, Decimal("6000"), True, True), None),
        (Employee(2, "FT2", EmployeeType.FULL_TIME, Decimal("2500"), False, False), None),
        (Employee(3, "PT1", EmployeeType.PART_TIME, Decimal("25"), True, False), 80),
        (Employee(4, "PT2", EmployeeType.PART_TIME, Decimal("30"), False, True), 140),
        (Employee(5, "C1", EmployeeType.CONTRACTOR, Decimal("400"), False, False), 12),
        (Employee(6, "C2", EmployeeType.CONTRACTOR, Decimal("150"), True, True), 20),
    ]
    result = processor.processMonthlyPayroll(employees)
    assert len(result.payslips) == 6
    assert result.totalGross >= money("0")
    assert result.totalNet <= result.totalGross
