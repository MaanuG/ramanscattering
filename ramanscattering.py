import numpy as np
import matplotlib.pyplot as plt

c = 3e10

materials = {
    "Graphene": {
        "modes": [1580, 2700],
        "widths": [15, 25],
        "d_alpha_dQ": [1, 1],
        "SERS": 1
    },
    "MoS2": {
        "modes": [383, 408],
        "widths": [10, 12],
        "d_alpha_dQ": [1, 1],
        "SERS": 1
    },
    "Gold Nanoparticles": {
        "modes": [500, 1000, 1500],
        "widths": [20, 20, 25],
        "d_alpha_dQ": [1, 1, 1],
        "SERS": 50
    }
}

nanoparticles = {
    "Gold NP": {"lambda_res": 530, "sigma_res": 30, "SERS_max": 50}  # peak SERS factor at 530 nm
}

def raman_intensity(d_alpha_dQ, SERS=1):
    return (d_alpha_dQ**2) * SERS

def gaussian(x, center, amplitude, width):
    return amplitude * np.exp(-((x - center)**2) / (2 * width**2))

def SERS_lambda(laser_wavelength, lambda_res, sigma_res, SERS_max):
    return SERS_max * np.exp(-((laser_wavelength - lambda_res)**2) / (2 * sigma_res**2))


laser_wavelength = float(input("Enter laser wavelength in nm (e.g., 532): "))

gold_SERS_factor = SERS_lambda(
    laser_wavelength,
    nanoparticles["Gold NP"]["lambda_res"],
    nanoparticles["Gold NP"]["sigma_res"],
    nanoparticles["Gold NP"]["SERS_max"]
)

x = np.linspace(0, 3000, 3000)  # Raman shift axis (cm^-1)
plt.figure(figsize=(10,6))

for material, props in materials.items():
    spectrum = np.zeros_like(x)

    # Determine SERS factor
    if "Nanoparticles" in material:
        SERS_factor = gold_SERS_factor
    else:
        SERS_factor = props["SERS"]

    for i, nu_m in enumerate(props["modes"]):
        intensity = raman_intensity(props["d_alpha_dQ"][i], SERS=SERS_factor)
        spectrum += gaussian(x, nu_m, intensity, props["widths"][i])

    spectrum /= spectrum.max()
    plt.plot(x, spectrum, lw=2, label=material)

plt.xlabel("Raman Shift (cm⁻¹)")
plt.ylabel("Normalized Intensity (a.u.)")
plt.title(f"Simulated Raman Spectra (Laser = {laser_wavelength} nm)")
plt.legend()
plt.grid(True)
plt.show()
