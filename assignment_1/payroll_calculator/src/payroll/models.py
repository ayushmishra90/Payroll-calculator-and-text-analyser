from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP
from enum import Enum
from typing import Dict, List


TWOPLACES = Decimal("0.01")


def money(value: Decimal | int | float | str) -> Decimal:
    """
    all to decimal with 2 places
    """
    d = value if isinstance(value, Decimal) else Decimal(str(value))
    return d.quantize(TWOPLACES, rounding=ROUND_HALF_UP)


class EmployeeType(str, Enum):
    FULL_TIME = "FULL_TIME"
    PART_TIME = "PART_TIME"
    CONTRACTOR = "CONTRACTOR"


@dataclass(frozen=True)
class Employee:
    id: int
    name: str
    employeeType: EmployeeType

    # FULL_TIME: fixed monthly salary
    # PART_TIME: hourly rate
    # CONTRACTOR: daily rate
    payRate: Decimal

    isUnionMember: bool = False
    hasRetirement: bool = False


@dataclass(frozen=True)
class PaySlip:
    employee: Employee
    grossPay: Decimal
    taxAmount: Decimal
    deductions: Dict[str, Decimal] = field(default_factory=dict)
    netPay: Decimal = Decimal("0.00")


@dataclass(frozen=True)
class PayrollResult:
    payslips: List[PaySlip]
    totalGross: Decimal
    totalTax: Decimal
    totalDeductions: Decimal
    totalNet: Decimal
