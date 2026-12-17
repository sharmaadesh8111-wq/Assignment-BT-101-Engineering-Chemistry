"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 3: Lubricants and Their Properties
Unit III - Lubricants and Lubrication
Faculty: Dr Namita Saxena
"""

def calculate_vi(u, l, h):
    """
    Calculate Viscosity Index (VI) using the standard formula for VI <= 100:
    VI = ((L - U) / (L - H)) * 100
    Where:
      U = Kinematic viscosity of test oil at 40°C (cSt)
      L = Kinematic viscosity at 40°C of a 0-VI reference oil having same viscosity at 100°C
      H = Kinematic viscosity at 40°C of a 100-VI reference oil having same viscosity at 100°C
    """
    if l == h:
        raise ValueError("Reference values L and H cannot be equal.")
    return ((l - u) / (l - h)) * 100


def analyze_lubricant():
    print("\n--- Lubricant Property Analysis ---")
    try:
        v40 = float(input("Enter kinematic viscosity at 40°C (U) in cSt: "))
        v100 = float(input("Enter kinematic viscosity at 100°C (Y) in cSt: "))
        if v100 <= 0:
            print("Error: Viscosity at 100°C must be greater than zero.")
            return

        viscosity_ratio = v40 / v100
        print(f"Viscosity Ratio (V40 / V100): {viscosity_ratio:.2f}")

        print("\nEnter reference oil values at 40°C (for same V100 from ASTM D2270 table):")
        l_val = float(input("Enter L (0-VI reference oil viscosity at 40°C): "))
        h_val = float(input("Enter H (100-VI reference oil viscosity at 40°C): "))

        vi = calculate_vi(v40, l_val, h_val)
        print(f"Calculated Viscosity Index (VI): {vi:.2f}")

        flash_pt = float(input("\nEnter Flash Point (°C): "))
        fire_pt = float(input("Enter Fire Point (°C): "))
        if fire_pt > flash_pt:
            print("Valid: Fire point is higher than Flash point.")
        else:
            print("Warning: Fire point must normally be higher than Flash point!")

        cloud_pt = float(input("\nEnter Cloud Point (°C): "))
        pour_pt = float(input("Enter Pour Point (°C): "))
        print(f"Cloud Point: {cloud_pt:.1f} °C | Pour Point: {pour_pt:.1f} °C")

    except ValueError as e:
        print(f"Error: {e}")


def compare_two_lubricants():
    print("\n--- Compare Two Lubricants by Viscosity Index (VI) ---")
    try:
        name1 = input("Enter name of Lubricant 1: ").strip() or "Lubricant 1"
        vi1 = float(input(f"Enter Viscosity Index (VI) of {name1}: "))

        name2 = input("Enter name of Lubricant 2: ").strip() or "Lubricant 2"
        vi2 = float(input(f"Enter Viscosity Index (VI) of {name2}: "))

        print("\n--- Comparison Result ---")
        if vi1 > vi2:
            print(f"{name1} has a higher Viscosity Index ({vi1:.2f} vs {vi2:.2f}).")
            print("It shows less change in viscosity with temperature and is generally preferred.")
        elif vi2 > vi1:
            print(f"{name2} has a higher Viscosity Index ({vi2:.2f} vs {vi1:.2f}).")
            print("It shows less change in viscosity with temperature and is generally preferred.")
        else:
            print(f"Both {name1} and {name2} have the same Viscosity Index ({vi1:.2f}).")
    except ValueError:
        print("Error: Please enter valid numeric values for VI.")


def main():
    while True:
        print("\n=== Assignment 3: Lubricant Property Calculator ===")
        print("1. Calculate & Check Lubricant Properties")
        print("2. Compare Two Lubricants (by VI)")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            analyze_lubricant()
        elif choice == "2":
            compare_two_lubricants()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
