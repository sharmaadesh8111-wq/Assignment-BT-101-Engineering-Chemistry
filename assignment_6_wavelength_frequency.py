"""
BT-101: Engineering Chemistry (Sem-I)
Programming Assignment No. 6: Wavelength to Frequency Conversion
Date: 12.12.2026 | Date of Submission: 15th Dec 2026 | M.M.: 10
Faculty: Dr Namita Saxena
"""

# Exact speed of light in vacuum (m/s)
SPEED_OF_LIGHT = 2.99792458e8


def convert_wavelength(wavelength_um):
    """
    Convert wavelength in micrometres (um) to frequency (Hz, THz)
    and wavenumber (cm^-1, m^-1) used in IR spectroscopy.

    Formulae:
      nu      = c / lambda
      nu_bar  = 1 / lambda
    """
    if wavelength_um <= 0:
        raise ValueError("Wavelength must be greater than zero.")

    wavelength_m = wavelength_um * 1e-6       # micrometres to metres
    wavelength_cm = wavelength_um * 1e-4      # micrometres to centimetres

    frequency_hz = SPEED_OF_LIGHT / wavelength_m
    frequency_thz = frequency_hz / 1e12

    wavenumber_cm_inv = 1.0 / wavelength_cm   # standard IR unit (cm^-1)
    wavenumber_m_inv = 1.0 / wavelength_m     # SI unit (m^-1)

    return {
        "wavelength_um": wavelength_um,
        "wavelength_m": wavelength_m,
        "frequency_hz": frequency_hz,
        "frequency_thz": frequency_thz,
        "wavenumber_cm_inv": wavenumber_cm_inv,
        "wavenumber_m_inv": wavenumber_m_inv,
    }


def classify_ir_region(wavenumber_cm_inv):
    """Identify the approximate IR spectral region from wavenumber (cm^-1)."""
    if 4000 <= wavenumber_cm_inv <= 14000:
        return "Near-IR Region"
    elif 400 <= wavenumber_cm_inv < 4000:
        return "Mid-IR Region (Most common for functional group analysis)"
    elif 10 <= wavenumber_cm_inv < 400:
        return "Far-IR Region"
    elif wavenumber_cm_inv > 14000:
        return "Shorter wavelength than IR (Visible / UV region)"
    else:
        return "Longer wavelength than IR (Microwave / Radio region)"


def main():
    while True:
        print("\n=== Assignment 6: Wavelength to Frequency & Wavenumber Converter ===")
        print("1. Convert Wavelength (in micrometres) to Frequency & Wavenumber")
        print("2. Exit")
        choice = input("Enter your choice (1-2): ").strip()

        if choice == "1":
            try:
                wl_um = float(input("Enter wavelength in micrometres (µm): "))
                res = convert_wavelength(wl_um)
                region = classify_ir_region(res["wavenumber_cm_inv"])

                print("\n--- Conversion Results ---")
                print(f"Speed of Light (c)      : {SPEED_OF_LIGHT:.8e} m/s")
                print(f"Wavelength (λ)          : {res['wavelength_um']:.4f} µm ({res['wavelength_m']:.4e} m)")
                print(f"Frequency (ν = c / λ)   : {res['frequency_hz']:.4e} Hz ({res['frequency_thz']:.4f} THz)")
                print(f"Wavenumber (ν̄ = 1 / λ)  : {res['wavenumber_cm_inv']:.2f} cm⁻¹ ({res['wavenumber_m_inv']:.4e} m⁻¹)")
                print(f"Spectral Region         : {region}")
            except ValueError as err:
                print(f"Error: {err if 'greater than zero' in str(err) else 'Please enter a valid numeric value.'}")
        elif choice == "2":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
