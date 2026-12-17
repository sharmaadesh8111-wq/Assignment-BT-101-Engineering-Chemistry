"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 1: Water Analysis and Hardness Calculation
Unit I - Water Chemistry
Faculty: Dr Namita Saxena
"""

def classify_hardness(hardness):
    """Classify water hardness based on mg/L (ppm) as CaCO3."""
    if hardness < 60:
        return "Soft"
    elif hardness < 120:
        return "Moderately Hard"
    elif hardness < 180:
        return "Hard"
    else:
        return "Very Hard"


def calculate_total_hardness():
    print("\n--- Total Hardness Calculation (EDTA Method) ---")
    try:
        sample_vol = float(input("Enter the volume of the water sample, S (mL): "))
        if sample_vol <= 0:
            print("Error: Volume of water sample must be greater than zero.")
            return
        edta_vol = float(input("Enter the volume of EDTA consumed, V (mL): "))
        edta_molarity = float(input("Enter the molarity of EDTA, M (mol/L): "))

        hardness = (edta_vol * edta_molarity * 100000) / sample_vol
        category = classify_hardness(hardness)

        print(f"\nTotal Hardness: {hardness:.2f} mg/L (ppm) as CaCO3")
        print(f"Water Hardness Category: {category}")
    except ValueError:
        print("Error: Please enter valid numeric values.")


def calculate_hardness_percentages():
    print("\n--- Percentage Contribution of Temporary & Permanent Hardness ---")
    try:
        temp_hardness = float(input("Enter temporary hardness (mg/L as CaCO3): "))
        perm_hardness = float(input("Enter permanent hardness (mg/L as CaCO3): "))
        total = temp_hardness + perm_hardness

        if total <= 0:
            print("Error: Total hardness must be greater than zero.")
            return

        temp_pct = (temp_hardness / total) * 100
        perm_pct = (perm_hardness / total) * 100

        print(f"\nTotal Hardness: {total:.2f} mg/L as CaCO3")
        print(f"Temporary Hardness Contribution: {temp_pct:.2f}%")
        print(f"Permanent Hardness Contribution: {perm_pct:.2f}%")
    except ValueError:
        print("Error: Please enter valid numeric values.")


def main():
    while True:
        print("\n=== Assignment 1: Water Quality Analysis Program ===")
        print("1. Calculate Total Hardness (EDTA Titration)")
        print("2. Calculate Temporary & Permanent Hardness Percentages")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            calculate_total_hardness()
        elif choice == "2":
            calculate_hardness_percentages()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
