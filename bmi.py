from typing import Tuple

def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    Calculates the Body Mass Index (BMI).
    Formula: weight (kg) / (height (m) ** 2)
    """
    if height_m <= 0:
        raise ValueError("Height must be greater than zero.")
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")

    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)


def get_bmi_category(bmi: float) -> Tuple[str, str, str]:
    """
    Determines category, theme color, and health recommendation based on BMI value.
    
    Returns:
        Tuple[str, str, str]: (Category Name, Hex Color, Health Tip)
    """
    if bmi < 18.5:
        category = "Underweight"
        color = "#2196F3"  # Blue
        tip = "Consider consulting a nutritionist to build a nutrient-rich meal plan."
    elif 18.5 <= bmi <= 24.9:
        category = "Normal Weight"
        color = "#4CAF50"  # Green
        tip = "Great job! Keep up the balanced diet and regular physical activity."
    elif 25.0 <= bmi <= 29.9:
        category = "Overweight"
        color = "#FF9800"  # Orange
        tip = "Incorporate regular cardiovascular workouts and monitor calorie intake."
    else:
        category = "Obese"
        color = "#F44336"  # Red
        tip = "Consult a healthcare professional for a tailored wellness and exercise strategy."

    return category, color, tip


def validate_inputs(name: str, age_str: str, weight_str: str, height_str: str) -> Tuple[str, int, float, float]:
    """
    Validates user input fields.

    Returns:
        Tuple[str, int, float, float]: Validated (name, age, weight_kg, height_m)
    
    Raises:
        ValueError: If validation fails with descriptive error text.
    """
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Please enter the user's full name.")

    try:
        age = int(age_str)
        if age <= 0 or age > 120:
            raise ValueError()
    except ValueError:
        raise ValueError("Age must be a positive whole number between 1 and 120.")

    try:
        weight = float(weight_str)
        if weight <= 0 or weight > 500:
            raise ValueError()
    except ValueError:
        raise ValueError("Weight must be a positive number in kg (1 - 500).")

    try:
        height = float(height_str)
        if height <= 0 or height > 300:
            raise ValueError()
    except ValueError:
        raise ValueError("Height must be a positive number in cm (1 - 300).")

    # Convert height from centimeters to meters for calculation
    height_m = height / 100.0

    return cleaned_name, age, weight, height_m