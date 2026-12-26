import numpy as np 
import matplotlib.pyplot as plt 

# ============================================================================= 
# PHYSICAL CONSTANTS AND EXPERIMENT PARAMETERS (WIMSHURST MACHINE) 
# ============================================================================= 
e_charge = 1.602176634e-19 # Elemental charge (C) 
m_electron = 9.1093837e-31 # Electron rest mass (kg) 
c_light = 299792458 # Speed of light (m/s) 

# Parameters extracted from the author's manuscript 
V_volts = 50000.0 # Operating potential (V) 
d_distance = 1.6315e-3 # Electrode separation (m) 
beta_geometric = 16317 # Local amplification factor 

# Calculated electric fields (Vector magnitudes in the x-direction) 
E_0 = V_volts / d_distance 
E_local = beta_geometric * E_0 

# Monte Carlo simulation configuration 
N_electrons = 50000 # Number of stochastic trajectories to simulate 

print(f"--- SIMULATION PARAMETERS ---") 
print(f"Base Field E_0: {E_0:.4e} V/m") 
print(f"Maximum Local Field E_local: {E_local:.4e} V/m") 
print(f"Theoretical Maximum Impact Energy: {V_volts/1000:.1f} keV\n") 

# ============================================================================= 
# MODULE 1: INTEGRATION OF LINEAR BALLISTIC ACCELERATION (KINEMATICS) 
# ============================================================================= 
# Since the macroscopic field E_0 is uniform between the electrodes, the acceleration 
# is constant. We calculate the final relativistic velocity just before impact. 

# Kinetic energy gained in vacuum (Joules) 
E_kin_joules = e_charge * V_volts 

# Final Lorentz factor (gamma) at the anode 
gamma_final = 1 + (E_kin_joules / (m_electron * c_light**2)) 
v_final = c_light * np.sqrt(1 - (1 / gamma_final**2)) 

print(f"--- KINEMATIC RESULTS AT ANODE ---") 
print(f"Final Lorentz factor (gamma): {gamma_final:.6f}")
print(f"Impact velocity (v_final): {v_final:.4e} m/s") 
print(f"Impact velocity: {(v_final/c_light)*100:.2f}% of the speed of light\n") 

# ============================================================================= 
# MODULE 2: MONTE CARLO SAMPLING - BREMSSTRAHLUNG SPECTRUM 
# ============================================================================= 
# Upon impacting the tungsten, the electrons undergo stochastic braking. 
# The photon energy distribution decays approximately linearly 
# down to the Duane-Hunt kinetic limit (simplified Kramers' Law). 

photon_energies_keV = [] 

# Initialization of the quantum Russian roulette for each simulated electron 
np.random.seed(42) # Fixed seed for scientific reproducibility 

for _ in range(N_electrons): 
    # Maximum available energy per electron in keV 
    E_max_keV = V_volts / 1000.0 
 
    # Stochastic sampling using Kramers' probability distribution 
    # An electron can emit photons with energies between 0 and E_max. 
    # The probability is higher for low energies (soft X-ray/gamma photons). 
    r1 = np.random.random() 
    r2 = np.random.random() 
 
    # Linear acceptance-rejection algorithm to simulate the bremsstrahlung spectrum 
    if r2 <= (1 - (r1 * E_max_keV) / E_max_keV): 
        E_photon = r1 * E_max_keV 
        if E_photon > 0.1: # Filtering out irrelevant infrared/thermal photons 
            photon_energies_keV.append(E_photon) 

# ============================================================================= 
# MODULE 3: GRAPHICAL PROCESSING OF RESULTS 
# ============================================================================= 
plt.rcParams['savefig.dpi'] = 300
plt.figure(figsize=(10, 6), dpi=100) 

# Histogram of the simulated emerging radiation 
counts, bins, patches = plt.hist(photon_energies_keV, bins=100, color='#1f77b4', 
                                 edgecolor='black', alpha=0.8, label='Simulated Bremsstrahlung Spectrum') 

# Dashed line marking the strict Duane-Hunt limit 
plt.axvline(x=V_volts/1000.0, color='red', linestyle='--', linewidth=2, 
            label=f'Duane-Hunt Limit ({V_volts/1000:.1f} keV)') 

# Formal axis configuration and academic typography 
plt.title('Stochastic Bremsstrahlung Radiation Spectrum at the Anode', fontsize=12, fontweight='bold') 
plt.xlabel('Emitted Photon Energy $E_\\gamma$ (keV)', fontsize=12) 
plt.ylabel('Stochastic Counts (Relative flux)', fontsize=12)
plt.tick_params(axis='both', labelsize=12) 
plt.xlim(0, (V_volts/1000.0) + 5) 
plt.grid(True, linestyle=':', alpha=0.6) 
plt.legend(loc='upper center', fontsize=12) 

# Final rendering 
plt.tight_layout() 
plt.show()
