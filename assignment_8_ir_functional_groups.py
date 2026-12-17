"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 8: IR Functional Group Identification
Date: 12.12.2026 | Date of Submission: 15th Dec 2026 | M.M.: 10
Faculty: Dr Namita Saxena
"""

# Dictionary-based database of IR absorption ranges (in cm^-1)
# Includes the core assignment sample data (C=O at ~1700, O-H at 3200-3600, C-H at 2850-3000)
# plus additional common organic functional groups as an extension.
IR_GROUPS = [
    {
        "min": 3200,
        "max": 3600,
        "group": "O–H",
        "bond_type": "O–H Stretch (Alcohols / Phenols)",
        "intensity": "Strong, broad",
        "core": True,
    },
    {
        "min": 2850,
        "max": 3000,
        "group": "C–H",
        "bond_type": "sp³ C–H Stretch (Alkanes)",
        "intensity": "Medium to strong",
        "core": True,
    },
    {
        "min": 1650,
        "max": 1750,
        "group": "C=O",
        "bond_type": "Carbonyl Stretch (Aldehydes, Ketones, Esters, Carboxylic acids; ~1700 cm⁻¹)",
        "intensity": "Very strong, sharp",
        "core": True,
    },
    {
        "min": 3300,
        "max": 3500,
        "group": "N–H",
        "bond_type": "N–H Stretch (Amines / Amides)",
        "intensity": "Medium (1 peak for 2°, 2 peaks for 1°)",
        "core": False,
    },
    {
        "min": 3000,
        "max": 3100,
        "group": "=C–H",
        "bond_type": "sp² C–H Stretch (Alkenes / Aromatics)",
        "intensity": "Medium",
        "core": False,
    },
    {
        "min": 2500,
        "max": 3300,
        "group": "O–H (Acid)",
        "bond_type": "O–H Stretch (Carboxylic acids, hydrogen-bonded)",
        "intensity": "Very broad",
        "core": False,
    },
    {
        "min": 2210,
        "max": 2260,
        "group": "C≡N",
        "bond_type": "Nitrile Stretch",
        "intensity": "Medium, sharp",
        "core": False,
    },
    {
        "min": 2100,
        "max": 2260,
        "group": "C≡C",
        "bond_type": "Alkyne Stretch",
        "intensity": "Weak to medium",
        "core": False,
    },
    {
        "min": 1600,
        "max": 1680,
        "group": "C=C",
        "bond_type": "Alkene Stretch",
        "intensity": "Variable to weak",
        "core": False,
    },
    {
        "min": 1450,
        "max": 1600,
        "group": "C=C (Aromatic)",
        "bond_type": "Aromatic Ring Stretch",
        "intensity": "Medium to weak",
        "core": False,
    },
    {
        "min": 1000,
        "max": 1300,
        "group": "C–O",
        "bond_type": "C–O Stretch (Alcohols, Ethers, Esters, Carboxylic acids)",
        "intensity": "Strong",
        "core": False,
    },
    {
        "min": 1020,
        "max": 1250,
        "group": "C–N",
        "bond_type": "C–N Stretch (Amines)",
        "intensity": "Medium to weak",
        "core": False,
    },
    {
        "min": 550,
        "max": 850,
        "group": "C–Cl",
        "bond_type": "C–Cl Stretch (Alkyl halides)",
        "intensity": "Strong",
        "core": False,
    },
]


def identify_functional_groups(wavenumber, core_only=False):
    """Return list of matching IR group dictionaries for the given wavenumber (cm^-1)."""
    matches = []
    for entry in IR_GROUPS:
        if core_only and not entry["core"]:
            continue
        if entry["min"] <= wavenumber <= entry["max"]:
            matches.append(entry)
    return matches


def display_reference_table():
    print("\n--- IR Absorption Reference Table ---")
    print(f"{'Range (cm⁻¹)':<15} {'Group':<16} {'Peak Type':<12} {'Description'}")
    print("-" * 82)
    for entry in IR_GROUPS:
        rng = f"{entry['min']}–{entry['max']}"
        tag = "[Sample]" if entry["core"] else "[Extended]"
        print(f"{rng:<15} {entry['group']:<16} {tag:<12} {entry['bond_type']}")


def search_peak(core_only=False):
    mode_label = "Core Sample Data" if core_only else "Full Extended Database"
    print(f"\n--- Identify Functional Group ({mode_label}) ---")
    try:
        peak = float(input("Enter IR peak wavenumber (cm⁻¹): "))
        if not (400 <= peak <= 4500):
            print("Warning: Typical Mid-IR spectra lie between 400 and 4000 cm⁻¹.")

        matches = identify_functional_groups(peak, core_only=core_only)

        if not matches:
            print(f"\nNo functional group match found for {peak:.1f} cm⁻¹ in {mode_label}.")
            if 400 <= peak < 1500:
                print("Note: This lies in the fingerprint region (400–1500 cm⁻¹), where many bending vibrations overlap.")
            return

        print(f"\nProbable Functional Group(s) at {peak:.1f} cm⁻¹:")
        for idx, m in enumerate(matches, start=1):
            print(f"  {idx}. {m['group']} ({m['min']}–{m['max']} cm⁻¹)")
            print(f"     Bond / Class : {m['bond_type']}")
            print(f"     Intensity    : {m['intensity']}")
    except ValueError:
        print("Error: Please enter a valid numeric wavenumber.")


def main():
    while True:
        print("\n=== Assignment 8: IR Functional Group Identification ===")
        print("1. Identify Peak (Full Extended Database)")
        print("2. Identify Peak (Assignment Core Sample Data: C=O, O–H, C–H)")
        print("3. View Complete IR Reference Table")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            search_peak(core_only=False)
        elif choice == "2":
            search_peak(core_only=True)
        elif choice == "3":
            display_reference_table()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
