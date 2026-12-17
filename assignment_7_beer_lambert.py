"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 7: Beer-Lambert Law Calculator (UV Spectroscopy)
Date: 12.12.2026 | Date of Submission: 15th Dec 2026 | M.M.: 10
Faculty: Dr Namita Saxena
"""

import math


def calculate_concentration(absorbance, molar_absorptivity, path_length):
    """
    Calculate concentration using Beer-Lambert Law: A = epsilon * c * l
    Rearranged: c = A / (epsilon * l)

    Parameters:
      absorbance (A)         : dimensionless (A >= 0)
      molar_absorptivity (ε) : L·mol⁻¹·cm⁻¹ (ε > 0)
      path_length (l)        : cm (l > 0)

    Returns:
      concentration in mol/L (M)
    """
    if absorbance < 0:
        raise ValueError("Absorbance cannot be negative.")
    if molar_absorptivity <= 0:
        raise ValueError("Molar absorptivity (ε) must be greater than zero.")
    if path_length <= 0:
        raise ValueError("Path length (l) must be greater than zero.")

    return absorbance / (molar_absorptivity * path_length)


def calculate_absorbance(molar_absorptivity, concentration, path_length):
    """Calculate absorbance: A = epsilon * c * l."""
    if molar_absorptivity <= 0 or concentration < 0 or path_length <= 0:
        raise ValueError("Molar absorptivity and path length must be > 0, and concentration >= 0.")
    return molar_absorptivity * concentration * path_length


def run_concentration_calculator():
    print("\n--- Calculate Concentration (c = A / (ε × l)) ---")
    try:
        absorbance = float(input("Enter Absorbance (A) [dimensionless]: "))
        molar_absorptivity = float(input("Enter Molar Absorptivity (ε) [L·mol⁻¹·cm⁻¹]: "))
        path_length = float(input("Enter Path Length (l) [cm]: "))

        conc_m = calculate_concentration(absorbance, molar_absorptivity, path_length)
        transmittance_pct = (10 ** (-absorbance)) * 100

        print("\n--- Results ---")
        print(f"Concentration (c)     : {conc_m:.6e} mol/L (M)")
        print(f"                        {conc_m * 1e3:.6f} mmol/L (mM)")
        print(f"                        {conc_m * 1e6:.4f} µmol/L (µM)")
        print(f"Percent Transmittance : {transmittance_pct:.2f}%  (from A = -log10(T))")
    except ValueError as err:
        print(f"Error: {err if any(k in str(err) for k in ('negative', 'greater than zero')) else 'Please enter valid numeric values.'}")


def run_absorbance_calculator():
    print("\n--- Calculate Absorbance (A = ε × c × l) ---")
    try:
        molar_absorptivity = float(input("Enter Molar Absorptivity (ε) [L·mol⁻¹·cm⁻¹]: "))
        concentration = float(input("Enter Concentration (c) [mol/L]: "))
        path_length = float(input("Enter Path Length (l) [cm]: "))

        absorbance = calculate_absorbance(molar_absorptivity, concentration, path_length)
        transmittance_pct = (10 ** (-absorbance)) * 100

        print("\n--- Results ---")
        print(f"Absorbance (A)        : {absorbance:.4f}")
        print(f"Percent Transmittance : {transmittance_pct:.2f}%")
    except ValueError as err:
        print(f"Error: {err if 'must be' in str(err) else 'Please enter valid numeric values.'}")


def run_transmittance_to_concentration():
    print("\n--- Calculate Concentration from % Transmittance ---")
    try:
        pct_t = float(input("Enter Percent Transmittance (%T) [0 < %T <= 100]: "))
        if not (0 < pct_t <= 100):
            print("Error: % Transmittance must be greater than 0 and at most 100.")
            return
        molar_absorptivity = float(input("Enter Molar Absorptivity (ε) [L·mol⁻¹·cm⁻¹]: "))
        path_length = float(input("Enter Path Length (l) [cm]: "))

        absorbance = 2.0 - math.log10(pct_t)
        conc_m = calculate_concentration(absorbance, molar_absorptivity, path_length)

        print("\n--- Results ---")
        print(f"Absorbance (A)        : {absorbance:.4f}")
        print(f"Concentration (c)     : {conc_m:.6e} mol/L (M)")
        print(f"                        {conc_m * 1e3:.6f} mmol/L (mM)")
    except ValueError as err:
        print(f"Error: {err if any(k in str(err) for k in ('negative', 'greater than zero')) else 'Please enter valid numeric values.'}")


def main():
    while True:
        print("\n=== Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy) ===")
        print("1. Calculate Concentration (given A, ε, l)")
        print("2. Calculate Absorbance (given ε, c, l)")
        print("3. Calculate Concentration from % Transmittance (given %T, ε, l)")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            run_concentration_calculator()
        elif choice == "2":
            run_absorbance_calculator()
        elif choice == "3":
            run_transmittance_to_concentration()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
