"""
graph.py - Matplotlib trend visualization for historical user records.
"""

from typing import List, Tuple
import matplotlib.pyplot as plt


def plot_bmi_history(name: str, records: List[Tuple[str, float]]) -> None:
    """
    Generates and displays a line plot of BMI changes over time for a given user.
    """
    if not records:
        return

    dates = [rec[0] for rec in records]
    bmis = [rec[1] for rec in records]

    plt.figure(figsize=(8, 5))
    plt.plot(dates, bmis, marker='o', color='#3F51B5', linewidth=2.5, markersize=8, label='BMI Value')

    # Draw healthy range boundaries
    plt.axhline(y=18.5, color='#2196F3', linestyle='--', alpha=0.7, label='Underweight Threshold (18.5)')
    plt.axhline(y=24.9, color='#4CAF50', linestyle='--', alpha=0.7, label='Normal Threshold (24.9)')
    plt.axhline(y=29.9, color='#FF9800', linestyle='--', alpha=0.7, label='Overweight Threshold (29.9)')

    plt.title(f"BMI History & Progress - {name.title()}", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Date & Time", fontsize=11, labelpad=10)
    plt.ylabel("BMI Value", fontsize=11, labelpad=10)
    plt.xticks(rotation=30, ha='right')
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(loc='upper right', frameon=True)
    plt.tight_layout()
    plt.show()