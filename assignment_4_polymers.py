"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 4: Polymer Classification and Identification
Unit IV - Polymer and Polymerization
Faculty: Dr Namita Saxena
"""

POLYMERS = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)",
        "type": "Thermoplastic",
        "monomers": "Vinyl chloride (CH2=CHCl)",
        "properties": "Rigid, flame-retardant, chemical-resistant, good electrical insulator.",
        "applications": "Pipes, cable insulation, window frames, raincoats, flooring.",
        "biodegradable": False
    },
    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate / Plexiglass)",
        "type": "Thermoplastic",
        "monomers": "Methyl methacrylate",
        "properties": "Transparent, lightweight, shatter-resistant, UV-resistant.",
        "applications": "Aircraft windows, lenses, skylights, automotive taillights, signs.",
        "biodegradable": False
    },
    "teflon": {
        "name": "Teflon (PTFE - Polytetrafluoroethylene)",
        "type": "Thermoplastic",
        "monomers": "Tetrafluoroethylene (CF2=CF2)",
        "properties": "Non-stick, high thermal stability, extremely chemically inert, low friction.",
        "applications": "Non-stick cookware, gaskets, seals, bearings, chemical linings.",
        "biodegradable": False
    },
    "nylon-6": {
        "name": "Nylon-6",
        "type": "Thermoplastic",
        "monomers": "Caprolactam",
        "properties": "High tensile strength, tough, abrasion-resistant, elastic.",
        "applications": "Tire cords, ropes, gears, textiles, carpets, bristles.",
        "biodegradable": False
    },
    "nylon-6,6": {
        "name": "Nylon-6,6",
        "type": "Thermoplastic",
        "monomers": "Hexamethylene diamine + Adipic acid",
        "properties": "High strength, heat-resistant, wear-resistant, rigid.",
        "applications": "Engineering plastics, bearings, gears, parachutes, bristles, fibers.",
        "biodegradable": False
    },
    "polyester": {
        "name": "Polyester (PET / Terylene)",
        "type": "Thermoplastic",
        "monomers": "Ethylene glycol + Terephthalic acid",
        "properties": "Strong, wrinkle-resistant, moisture-resistant, recyclable.",
        "applications": "Textiles, beverage bottles, packaging films, safety belts.",
        "biodegradable": False
    },
    "phenol-formaldehyde resin": {
        "name": "Phenol-Formaldehyde Resin (Bakelite)",
        "type": "Thermosetting",
        "monomers": "Phenol + Formaldehyde",
        "properties": "Hard, rigid, heat-resistant, excellent electrical insulator, infusible.",
        "applications": "Electrical switches, plugs, handles, laminates, adhesives.",
        "biodegradable": False
    },
    "urea-formaldehyde resin": {
        "name": "Urea-Formaldehyde Resin",
        "type": "Thermosetting",
        "monomers": "Urea + Formaldehyde",
        "properties": "Colorless, hard, chemical-resistant, good adhesive properties.",
        "applications": "Plywood adhesives, unbreakable crockery, buttons, electrical fittings.",
        "biodegradable": False
    },
    "buna-n": {
        "name": "Buna-N (Nitrile Rubber)",
        "type": "Elastomer (Synthetic Rubber)",
        "monomers": "1,3-Butadiene + Acrylonitrile",
        "properties": "Excellent resistance to oils, fuels, solvents, and abrasion.",
        "applications": "Oil seals, fuel hoses, gaskets, conveyor belts, tank linings.",
        "biodegradable": False
    },
    "buna-s": {
        "name": "Buna-S (SBR - Styrene-Butadiene Rubber)",
        "type": "Elastomer (Synthetic Rubber)",
        "monomers": "1,3-Butadiene + Styrene",
        "properties": "High abrasion resistance, good load-bearing capacity, tough.",
        "applications": "Automobile tires, footwear soles, cable insulation, floor tiles.",
        "biodegradable": False
    },
    # Biodegradable polymers (Additional Task)
    "phbv": {
        "name": "PHBV (Poly-β-hydroxybutyrate-co-β-hydroxyvalerate)",
        "type": "Thermoplastic (Biodegradable)",
        "monomers": "3-Hydroxybutanoic acid + 3-Hydroxypentanoic acid",
        "properties": "Biodegradable, biocompatible, thermoplastic polyester.",
        "applications": "Controlled drug delivery capsules, specialty packaging, orthopedic devices.",
        "biodegradable": True
    },
    "pla": {
        "name": "PLA (Polylactic Acid)",
        "type": "Thermoplastic (Biodegradable)",
        "monomers": "Lactic acid",
        "properties": "Compostable, derived from renewable resources (corn starch/sugarcane).",
        "applications": "Biodegradable packaging, disposable cutlery, 3D printing filament, sutures.",
        "biodegradable": True
    }
}


def display_polymer_info(p):
    print(f"\nName          : {p['name']}")
    print(f"Type          : {p['type']}")
    print(f"Monomer(s)    : {p['monomers']}")
    print(f"Properties    : {p['properties']}")
    print(f"Applications  : {p['applications']}")
    print(f"Biodegradable : {'Yes' if p['biodegradable'] else 'No'}")


def main():
    while True:
        print("\n=== Assignment 4: Polymer Identification System ===")
        print("1. Search / Identify a Polymer by Name")
        print("2. List All Non-Biodegradable Polymers")
        print("3. List Biodegradable Polymers")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            query = input("Enter polymer name (e.g., PVC, PMMA, Teflon, Nylon-6, Buna-N, PLA): ").strip().lower()
            if query in POLYMERS:
                display_polymer_info(POLYMERS[query])
            else:
                print(f"Polymer '{query}' not found. Available entries: {', '.join(POLYMERS.keys())}")
        elif choice == "2":
            print("\n--- Common Engineering (Non-Biodegradable) Polymers ---")
            for p in POLYMERS.values():
                if not p["biodegradable"]:
                    display_polymer_info(p)
        elif choice == "3":
            print("\n--- Biodegradable Polymers ---")
            for p in POLYMERS.values():
                if p["biodegradable"]:
                    display_polymer_info(p)
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
