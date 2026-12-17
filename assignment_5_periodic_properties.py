"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 5: Periodic Properties and Electronic Configuration
Unit VII - Periodic Properties
Faculty: Dr Namita Saxena
"""

# Aufbau filling order: (subshell, n, l_type, capacity)
AUFBAU_ORDER = [
    ("1s", 1, "s", 2),
    ("2s", 2, "s", 2), ("2p", 2, "p", 6),
    ("3s", 3, "s", 2), ("3p", 3, "p", 6),
    ("4s", 4, "s", 2), ("3d", 3, "d", 10), ("4p", 4, "p", 6),
    ("5s", 5, "s", 2), ("4d", 4, "d", 10), ("5p", 5, "p", 6),
    ("6s", 6, "s", 2), ("4f", 4, "f", 14), ("5d", 5, "d", 10), ("6p", 6, "p", 6),
    ("7s", 7, "s", 2), ("5f", 5, "f", 14), ("6d", 6, "d", 10), ("7p", 7, "p", 6),
]

FIRST_20_ELEMENTS = [
    (1, "H", "Hydrogen"), (2, "He", "Helium"), (3, "Li", "Lithium"),
    (4, "Be", "Beryllium"), (5, "B", "Boron"), (6, "C", "Carbon"),
    (7, "N", "Nitrogen"), (8, "O", "Oxygen"), (9, "F", "Fluorine"),
    (10, "Ne", "Neon"), (11, "Na", "Sodium"), (12, "Mg", "Magnesium"),
    (13, "Al", "Aluminium"), (14, "Si", "Silicon"), (15, "P", "Phosphorus"),
    (16, "S", "Sulfur"), (17, "Cl", "Chlorine"), (18, "Ar", "Argon"),
    (19, "K", "Potassium"), (20, "Ca", "Calcium"),
]


def get_electronic_configuration(z):
    """Returns (config_str, period, block, valence_electrons, classification)."""
    remaining = z
    filled = []
    max_n = 0
    last_block = ""

    for subshell, n, l_type, cap in AUFBAU_ORDER:
        if remaining <= 0:
            break
        e = min(remaining, cap)
        filled.append((subshell, n, l_type, e))
        if n > max_n:
            max_n = n
        last_block = l_type
        remaining -= e

    config_str = " ".join(f"{sub}^{e}" for sub, _, _, e in filled)

    # Valence electrons: electrons in outermost shell (highest n)
    valence = sum(e for _, n, _, e in filled if n == max_n)

    if last_block in ("s", "p"):
        classification = "Representative Element"
    elif last_block == "d":
        classification = "Transition Element"
    else:
        classification = "Inner-Transition Element"

    return config_str, max_n, last_block, valence, classification


def analyze_element():
    print("\n--- Electronic Configuration & Periodic Properties ---")
    try:
        z = int(input("Enter atomic number (1-118): "))
        if not (1 <= z <= 118):
            print("Error: Atomic number must be between 1 and 118.")
            return

        config, period, block, valence, classification = get_electronic_configuration(z)
        print(f"\nAtomic Number            : {z}")
        print(f"Electronic Configuration : {config}")
        print(f"Period                   : {period}")
        print(f"Block                    : {block}-block")
        print(f"Valence Electrons        : {valence}")
        print(f"Classification           : {classification}")
    except ValueError:
        print("Error: Please enter a valid integer.")


def show_first_20_database():
    print("\n--- Database of First 20 Elements ---")
    print(f"{'Z':<4} {'Sym':<5} {'Name':<12} {'Valence e-':<12} {'Electronic Configuration'}")
    print("-" * 68)
    for z, sym, name in FIRST_20_ELEMENTS:
        config, _, _, valence, _ = get_electronic_configuration(z)
        print(f"{z:<4} {sym:<5} {name:<12} {valence:<12} {config}")


def main():
    while True:
        print("\n=== Assignment 5: Periodic Properties Calculator ===")
        print("1. Analyze Element by Atomic Number")
        print("2. Display First 20 Elements Database")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            analyze_element()
        elif choice == "2":
            show_first_20_database()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1-3.")


if __name__ == "__main__":
    main()
