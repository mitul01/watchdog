"""
Data transfer objects used across watchdog bots
"""

from dataclasses import dataclass

@dataclass
class ExpenseSplitInputDTO:
    """
    Expense Split DTO
    """
    userId: str
    amount: float
