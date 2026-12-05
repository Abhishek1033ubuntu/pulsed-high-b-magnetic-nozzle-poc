# Pulsed High-B Magnetic Nozzle Detachment & Plume Collimation POC

[![Release](https://img.shields.io/badge/Release-v1.2.0--poc-brightgreen)](#repository-contents)
[![Status](https://img.shields.io/badge/Status-Simulated%20POC%20Complete-success)](#executive-summary--problem-statement)
[![Domain](https://img.shields.io/badge/Domain-Electrodeless%20Plasma%20Propulsion-blue)](#executive-summary--problem-statement)
[![Propellant](https://img.shields.io/badge/Primary%20Propellant-Xenon%20(Xe%2B)-purple)](#stage-4-si-scaling--propellant-selection-argon-vs-xenon)
[![Solver](https://img.shields.io/badge/Simulation-1D%20Unit%20%26%202D%20Axisymmetric%20PIC-orange)](#stage-6-2d-axisymmetric-rz-xenon-pic-alignment--tangentiality)
[![Platform](https://img.shields.io/badge/Runtime-Google%20Colab%20%2F%20Python-yellow)](#repository-contents)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-a6ce39)](#attribution--copyright) 
[![Copyright](https://img.shields.io/badge/Copyright-2026%20Abhishek%20Singh-lightgrey)](#attribution--copyright) 
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](#attribution--copyright) 
[![Team Gemini AI Support](https://img.shields.io/badge/Team%20Gemini%20AI-Collaborative%20Support-1A73E8?style=for-the-badge&logo=google&logoColor=white)](#attribution--copyright) 
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24859908-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.24859908)  

**Principal Investigator / Lead Author:** Abhishek Singh | UIDAI: 9414 9122 9013   
**ORCID:** https://orcid.org/0009-0004-6913-096X  
**GitHub:** https://github.com/Abhishek1033ubuntu  
**AI Collaborative Support:** Team Gemini AI Support

---

## Executive Summary & Problem Statement

Electrodeless plasma thrusters avoid physical electrode erosion by accelerating plasma along a diverging magnetic nozzle. Under continuous-wave magnetic fields, however, plasma remains coupled to closed magnetic field lines via **frozen-in flux**, causing downstream plasma to curve back along dipole loops rather than detaching cleanly. Incomplete detachment introduces backward Lorentz drag, lowers net axial thrust, and risks plume impingement on spacecraft surfaces.

This repository documents a simulated **Proof-of-Concept (POC)** case study investigating **rapidly pulsed high-B magnetic nozzle detachment** paired with **synchronized B + E phase timing**, **Xenon (Xe<sup>+</sup>) propellant selection**, **Sub-Atomic Materials Suite** screening, and **2D axisymmetric (r, z) kinetic particle-in-cell (PIC)** field alignment and measured tangentiality.

* **Core Challenge:** Break frozen-in flux confinement via fast magnetic field collapse without sacrificing axial acceleration, inducing excessive switching transients, or suffering wide post-release radial divergence.
* **Scope Boundary:** Research-grade simulation and materials-screening POC only (no physical hardware build or procurement bill of materials included in this POC).

---

## Iterative Path: From Problem Definition to Challenge Mitigation

### Stage 1: Sub-Atomic Materials Suite Screening & Ranking
Evaluated candidate materials across electromagnetic, structural, and dielectric figures of merit (FoM<sub>wind</sub>, FoM<sub>form</sub>, FoM<sub>diel</sub>) to handle pulsed field transients and thermal loads:

* **Pulsed Windings:** Striated/filamentary REBCO and aligned stranded Cu-CNT composites ranked ahead of conventional OFHC Cu and CuCrZr for lower AC/skin-depth loss and controlled pulse heating.
* **Coil Formers & Structural Supports:** Continuous-fiber SiC<sub>f</sub>/SiC ceramic matrix composites and high-purity AlN ranked top to keep electrical conductivity low (σ<sub>e</sub> < 10<sup>-4</sup> S/m) and magnetic diffusion time short (τ<sub>diff</sub> < 0.05 τ<sub>fall</sub>), suppressing parasitic eddy currents.
* **High-Voltage Dielectrics:** Al<sub>2</sub>O<sub>3</sub>/HfO<sub>2</sub> nanolaminate stacks and dense amorphous Al<sub>2</sub>O<sub>3</sub> selected for high breakdown hold-off (E<sub>bd</sub> ≥ 300 MV/m) against inductive L(dI/dt) transients.

### Stage 2: Unit-Basis (B = 1, Plasma = 1) Attachment & Detachment Mapping
* Mapped dimensionless detachment D&#770; across normalized axial distance z&#770; ∈ [0, 2.5] using local plasma beta (β&#770;<sub>loc</sub>), ion magnetization (Ω&#770;), and fall-to-transit time ratio (τ&#770;<sub>ratio</sub>).
* Identified the 50% detachment transition near **z&#770;<sub>50</sub> ≈ 0.49–0.50** (D&#770; = 0.506), approaching **D&#770; = 0.998** by z&#770; = 1.0, and showed that programmed switching (η<sub>sw</sub> = 0.65) shifts detachment upstream without relying solely on an instantaneous field shutoff.

### Stage 3: Coupled B&#770; + E&#770; Phase Delay Optimization
* Swept axial magnetic collapse station (z&#770;<sub>switch</sub>) and normalized temporal phase delay (Δτ&#770;) between the axial electric acceleration pulse and magnetic collapse switch.
* Found an optimal operating point near **z&#770;<sub>switch</sub> = 0.710** and **Δτ&#770; = +0.150** (E-field acceleration leading B-collapse), increasing exit detached unit jet power by **2.9x** (from P&#770;<sub>jet</sub> = 0.087 to **0.252**) with a smoothed exit divergence of **6.42°** (cos θ<sub>eff</sub> = 0.9937).

### Stage 4: SI Scaling & Propellant Selection (Argon vs. Xenon)
* Scaled the unit profile to a representative nozzle baseline (d<sub>ref</sub> = 6.0 cm, L<sub>ref</sub> = 12.0 cm, B<sub>ref</sub> = 0.25 T / 0.45 T peak, n<sub>ref</sub> = 1.5 × 10<sup>19</sup> m<sup>-3</sup>, T<sub>e</sub> = 15 eV).
* **Selected Xenon (Xe<sup>+</sup>):** At z = 12 cm, Xenon and Argon both yield **463.4 mN** instantaneous exit thrust in the single-temperature scaling, but Xenon achieves **1.81x higher thrust-to-power efficiency** (115.3 mN/kW at 4.02 kW vs. 63.6 mN/kW at 7.29 kW for Argon) and an ion Larmor radius **r<sub>Li</sub> = 4.12 cm** close to the beam radius (4.36 cm), supporting demagnetization. Argon remains higher in specific impulse (3,209 s vs. 1,770 s for Xenon).

### Stage 5: Xenon Pulse Duration, Impulse Bit & PRF Scaling
* For Xenon across L<sub>ref</sub> = 12 cm (mean transit speed 12.72 km/s, exit speed 17.36 km/s), computed **τ<sub>transit</sub> = 9.43 μs**, active pulse duration **τ<sub>pulse</sub> = 11.32 μs**, and impulse bit **I<sub>bit</sub> = 3.78 μN·s** per pulse.
* Swept Pulse Repetition Frequency (PRF) from **0.5 kHz to 50 kHz**, obtaining **37.76 mN** time-averaged thrust and **0.33 kW** average detached jet power at **10 kHz** (11.3% duty cycle), and **75.52 mN** at **20 kHz** (22.6% duty cycle).

### Stage 6: 2D Axisymmetric (r, z) Xenon PIC Alignment & Tangentiality
* **Initial 2D Kinetic Spread:** A 2D Boris-pusher PIC simulation (4,000 Xe<sup>+</sup> macro-ions, B<sub>throat</sub> = 0.45 T, z<sub>sw</sub> = 8.5 cm) showed **43.34°** mean divergence and a **23.32 cm** 86%-flux beam diameter at z = 12 cm.
* **Electrostatic Ring Evaluation:** Tested a positively charged focusing ring to pull positive Xe<sup>+</sup> ions inward, but omitted rings from the final architecture to keep the thruster genuinely electrodeless and avoid plasma electron Debye shielding, electron drain, and electrode sputtering.
* **Ring-Free Field Alignment & Measured Tangentiality:** Strengthened early axial acceleration (E<sub>z</sub> = 16.0 kV/m centered near z = 4.5 cm), lowered radial magnetic kick (B<sub>r</sub> factor 0.10), set collapse at **z<sub>sw</sub> = 6.8 cm**, and tested azimuthal swirl gains (0.00, 0.35, 0.70).
* **Mitigation Achieved:** At **Gain = 0.35**, mean 2D divergence drops to **27.91°** (27.42° at Gain = 0.00), 3D linearity reaches **cos θ<sub>3D</sub> = 0.8805**, 86%-flux beam diameter tightens to **18.60 cm**, mean axial exit velocity reaches **33.27 km/s** (35.64 km/s max), and aligned instantaneous thrust reaches **2,160.22 mN** (**36.00 kW** aligned jet power). Higher swirl (Gain = 0.70) slightly increases divergence (28.49°) and trims thrust (2,137.34 mN), bounding tangentiality to a controlled, measured regime.

---

## Additional Work Completed in This Study

* **Soft-Min Beam Expansion Smoothing:** Replaced the hard diameter cap with a smooth log-sum-exp transition to remove derivative _inks in radial expansion and directionality curves.
* **Flux-Consistent 2D Exit Diagnostics:** Reformulated 2D PIC exit thrust and jet power using mass-flow and per-ion axial projection (cos θ) to prevent unnormalized step-count inflation.
* **Tangentiality vs. Linearity Sensitivity Sweep:** Quantified how azimuthal velocity (v<sub>θ</sub>) trades off against 3D axial linearity (cos θ<sub>3D</sub>) and centrifugal radial spread.

---

## Repository Contents

* `README.md` — Case study overview, badges, iterative methodology, and mitigation results.
* `CHANGELOG.md` — Release history including `v1.1.0-poc`.
* `CITATION.cff` — Metadata citation file for Abhishek Singh and Team Gemini AI Support.
* `References.md` — International background references, active links, and IP policy.
* `scripts/xenon_2d_pic_alignment_tangentiality.py` — Self-contained Google Colab Python script for the 2D axisymmetric Xenon PIC simulation and tangentiality sweep.

---

## References & Technical Links

* **International Literature & Active Links:** See [References.md](References.md) for peer-reviewed and archival references on magnetic nozzle acceleration, frozen-in flux detachment, Larmor demagnetization, and plume expansion.
* **Author ORCID:** https://orcid.org/0009-0004-6913-096X
* **GitHub Profile:** https://github.com/Abhishek1033ubuntu

---

## Attribution & Copyright

Copyright (c) 2026 Abhishek Singh. Licensed under the Apache License, Version 2.0 (`Apache-2.0`).  
Authored by **Abhishek Singh** (ORCID: https://orcid.org/0009-0004-6913-096X) with **Team Gemini AI Support** collaboration.

---

## ⚡ Support

| Platform | Link |
| :--- | :--- |
| **PayPal** | [![PayPal](https://img.shields.io/badge/Donate-PayPal-blue.svg?logo=paypal)](https://www.paypal.me/Abhishek1033ubuntu) |
| **GitHub Sponsors** | [![GitHub Sponsors](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa.svg?logo=github)](https://github.com/sponsors/Abhishek1033ubuntu) |
