# Electrostatic Monte Carlo & Bremsstrahlung Radiation Simulation

This component implements the algorithmic definition and computational modeling of high-voltage electrostatic electron acceleration and subsequent stochastic braking (Bremsstrahlung emission) within a Wimshurst machine framework. It evaluates relativistic impact dynamics and spectral radiation distributions.

## 📊 Visual Output

The script renders an advanced diagnostic layout centered on the emerging radiation properties:
* **Stochastic Bremsstrahlung Radiation Spectrum:** A high-resolution histogram displaying the energy distribution (\(E_\gamma\)) of emitted photons across 50,000 simulated electron trajectories. It demonstrates the linear probability decay characteristic of soft X-ray/gamma production under simplified Kramers' Law.
* **Duane-Hunt Boundary Mapping:** A red dashed vertical reference line marking the absolute thermodynamic threshold (\(V_{\text{volts}}/1000\) keV) to validate that no non-physical high-energy photons bypass the conservation constraints.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes full relativistic ballistic velocity profiles yielding a final Lorentz factor (\(\gamma\)) via input anode potentials. It uses a linear acceptance-rejection Monte Carlo sampling algorithm to model the discrete energy drops upon tungsten impact.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Employs a fixed reproducible seed matrix (`seed(42)`) to evaluate large-scale stochastic tracking without computational variance across deployment runs.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python electrostatic_monte_carlo_bremsstrahlung.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
