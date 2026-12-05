# Changelog

## [1.1.0-poc] - 2026-12-05

### Added
* **2D Axisymmetric (r, z) Xenon PIC Alignment & Tangentiality Script (`scripts/xenon_2d_pic_alignment_tangentiality.py`):** Added 2D Boris-pusher ion simulation for Xenon (Xe<sup>+</sup>) with early axial E<sub>z</sub> acceleration, low radial kick (B<sub>r</sub> factor 0.10), programmed magnetic collapse at z<sub>sw</sub> = 6.8 cm, and azimuthal swirl gain sweep (0.00, 0.35, 0.70).
* **International Literature & Active Links (`References.md`):** Added foundational and review references on magnetic nozzle acceleration, frozen-in flux detachment, Larmor demagnetization, and plume expansion.
* **Complete Iterative Case Study Documentation (`README.md`):** Documented the full progression from problem definition and Sub-Atomic Materials Suite screening through unit-basis detachment, synchronized B&#770; + E&#770; phase optimization, Argon vs. Xenon SI/PRF scaling, and 2D ring-free field alignment.

### Changed
* **Plume Collimation & Thrust Results (Gain = 0.35):** Reduced 2D mean divergence from 43.34° to 27.91° (27.42° at Gain = 0.00), achieved 3D linearity cos θ<sub>3D</sub> = 0.8805, tightened 86%-flux beam diameter to 18.60 cm, and reached 33.27 km/s mean axial exit velocity with 2,160.22 mN aligned thrust (36.00 kW aligned jet power).
* **Electrodeless Architecture Decision:** Omitted charged focusing rings in favor of ring-free field alignment to preserve true electrodeless operation and avoid plasma electron Debye shielding, electron drain, and sputtering.
* **Metadata & Attribution:** Updated `CITATION.cff` to `v1.1.0-poc` with attribution to Abhishek Singh and Team Gemini AI Support collaboration.

## [1.0.0-poc] - 2026-12-05
* Initial simulated POC release covering unit-basis detachment mapping, B&#770; + E&#770; phase timing, Argon vs. Xenon SI scaling, Xenon PRF/impulse-bit analysis, and Sub-Atomic Materials Suite candidate rankings.
