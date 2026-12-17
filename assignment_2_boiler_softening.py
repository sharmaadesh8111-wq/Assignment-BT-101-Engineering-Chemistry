"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 2: Boiler Water Treatment and Softening
Unit II - Boiler Problems and Softening Methods
Faculty: Dr Namita Saxena
"""

def calculate_lime_soda():
    print("\n--- Lime-Soda Process Chemical Requirement Calculator ---")
    try:
        volume = float(input("Enter the volume of water to be treated (in liters): "))
        if volume <= 0:
            print("Error: Volume must be greater than zero.")
            return

        print("\nEnter salt concentrations in mg/L (ppm) as given (enter 0 if absent):")
        ca_hco3 = float(input("Ca(HCO3)2 (M.W. 162): "))
        mg_hco3 = float(input("Mg(HCO3)2 (M.W. 146): "))
        ca_so4 = float(input("CaSO4 (M.W. 136): "))
        ca_cl2 = float(input("CaCl2 (M.W. 111): "))
        mg_so4 = float(input("MgSO4 (M.W. 120): "))
        mg_cl2 = float(input("MgCl2 (M.W. 95): "))

        # Convert each salt to CaCO3 equivalents (mg/L)
        eq_ca_hco3 = ca_hco3 * (100 / 162)
        eq_mg_hco3 = mg_hco3 * (100 / 146)
        eq_ca_so4 = ca_so4 * (100 / 136)
        eq_ca_cl2 = ca_cl2 * (100 / 111)
        eq_mg_so4 = mg_so4 * (100 / 120)
        eq_mg_cl2 = mg_cl2 * (100 / 95)

        # Theoretical Lime requirement (in mg/L):
        # (74/100) * [Ca(HCO3)2 + 2*Mg(HCO3)2 + MgSO4 + MgCl2]
        lime_mg_per_l = (74 / 100) * (eq_ca_hco3 + 2 * eq_mg_hco3 + eq_mg_so4 + eq_mg_cl2)

        # Theoretical Soda requirement (in mg/L):
        # (106/100) * [CaSO4 + CaCl2 + MgSO4 + MgCl2]
        soda_mg_per_l = (106 / 100) * (eq_ca_so4 + eq_ca_cl2 + eq_mg_so4 + eq_mg_cl2)

        total_lime_g = (lime_mg_per_l * volume) / 1000
        total_soda_g = (soda_mg_per_l * volume) / 1000
        total_chemical_g = total_lime_g + total_soda_g

        print("\n--- Results ---")
        print(f"Theoretical Lime Requirement : {total_lime_g:.4f} g ({total_lime_g/1000:.6f} kg)")
        print(f"Theoretical Soda Requirement : {total_soda_g:.4f} g ({total_soda_g/1000:.6f} kg)")
        print(f"Total Chemical Requirement   : {total_chemical_g:.4f} g ({total_chemical_g/1000:.6f} kg)")
    except ValueError:
        print("Error: Please enter valid numeric values.")


def compare_softening_methods():
    methods = {
        "1": {
            "name": "Lime-Soda Process",
            "principle": (
                "Soluble calcium and magnesium salts causing hardness are converted into "
                "insoluble precipitates (CaCO3 and Mg(OH)2) by adding calculated amounts "
                "of lime [Ca(OH)2] and soda [Na2CO3], which are then removed by filtration."
            ),
            "advantages": [
                "Very economical for treating large volumes of water.",
                "Reduces mineral content of water (especially temporary hardness).",
                "Increases pH, reducing corrosion in pipes and boilers.",
                "Partially removes iron and manganese salts as well."
            ]
        },
        "2": {
            "name": "Zeolite (Permutit) Process",
            "principle": (
                "Hard water is passed through a bed of hydrated sodium aluminosilicate "
                "(Na2O·Al2O3·xSiO2·yH2O). Ca2+ and Mg2+ ions are exchanged with Na+ ions "
                "of the zeolite. The exhausted bed is regenerated with brine (NaCl) solution."
            ),
            "advantages": [
                "Removes hardness almost completely (down to ~10 ppm).",
                "Equipment is compact and easy to operate.",
                "No sludge is formed during the process.",
                "Automatically adjusts to varying water hardness."
            ]
        },
        "3": {
            "name": "Ion Exchange (Demineralization) Process",
            "principle": (
                "Hard water passes through a cation exchange resin (replaces Ca2+, Mg2+, Na+ "
                "with H+) followed by an anion exchange resin (replaces Cl-, SO4(2-), NO3- "
                "with OH-). H+ and OH- combine to form pure water (H2O)."
            ),
            "advantages": [
                "Produces completely demineralized/deionized water (0-2 ppm hardness).",
                "Can treat highly acidic or alkaline water.",
                "Resins can be regenerated using dilute acids (HCl/H2SO4) and alkalis (NaOH).",
                "Ideal for high-pressure boilers."
            ]
        }
    }

    while True:
        print("\n--- Water Softening Methods Comparison ---")
        print("1. Lime-Soda Process")
        print("2. Zeolite Process")
        print("3. Ion Exchange Process")
        print("4. Back to Main Menu")
        choice = input("Select a method to view details (1-4): ").strip()

        if choice in methods:
            m = methods[choice]
            print(f"\nMethod: {m['name']}")
            print(f"Working Principle: {m['principle']}")
            print("Major Advantages:")
            for adv in m["advantages"]:
                print(f"  - {adv}")
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please select 1-4.")


def main():
    while True:
        print("\n=== Assignment 2: Boiler Water Treatment & Softening ===")
        print("1. Calculate Lime-Soda Requirement")
        print("2. Explain & Compare Softening Methods")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            calculate_lime_soda()
        elif choice == "2":
            compare_softening_methods()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
