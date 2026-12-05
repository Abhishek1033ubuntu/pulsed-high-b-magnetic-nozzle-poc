import numpy as np
import matplotlib.pyplot as plt

# Release: v1.1.0-poc | Author: Abhishek Singh | AI Support: Team Gemini AI Support
# 2D Axisymmetric (r, z) Xenon PIC Simulation: Pulsed High-B Magnetic Nozzle
# with Field Alignment & Measured Tangentiality for Directed Thrust

Nr, Nz = 50, 100
R_max = 0.16          # m (16 cm radial domain)
Z_max = 0.25          # m (25 cm axial domain)
r = np.linspace(0.0, R_max, Nr)
z = np.linspace(0.0, Z_max, Nz)
dr = r[1] - r[0]
dz = z[1] - z[0]
R, Z = np.meshgrid(r, z, indexing="ij")

# Pulsed Magnetic Field Profile (with programmed collapse near z_sw)
B_throat = 0.55       # T
L_scale = 0.11        # m
z_sw = 0.068          # m (programmed collapse station)
retention = 0.18      # residual field fraction post-collapse
collapse_mask = 1.0 / (1.0 + np.exp(-(Z - z_sw) / 0.010))

B_z = B_throat * np.exp(-Z / L_scale) * (1.0 - collapse_mask * (1.0 - retention))
dBz_dz = np.gradient(B_z, dz, axis=1)
B_r = -0.10 * R * dBz_dz  # low radial kick during nozzle expansion
B_mag = np.sqrt(B_z**2 + B_r**2)

# Electric Field Profile: Early Axial Acceleration + Minimal Radial + Measured Tangential Drive
E_z = 16.0e3 * np.exp(-((Z - 0.045) / 0.045) ** 2) * np.exp(-(R / 0.08) ** 2)
E_r = -2.0e1 * (R / 0.05) * np.exp(-((Z - 0.065) / 0.05) ** 2)
E_theta = 1.8e3 * np.exp(-((Z - 0.040) / 0.030) ** 2) * (R / 0.04)

# Xenon Ion (Xe+) & Throat Flux Parameters
e_q = 1.60217663e-19
amu = 1.66053907e-27
m_xe = 131.293 * amu
Te_eV = 15.0
c_s = np.sqrt(e_q * Te_eV / m_xe)

n_throat = 1.5e19     # m^-3
r_throat = 0.03       # m
A_throat = np.pi * (r_throat**2)
v_inj = 2.4 * c_s
total_ion_flux_s = n_throat * A_throat * v_inj
m_dot = m_xe * total_ion_flux_s

dt = 5.0e-8           # s (50 ns)
n_steps = 360         # 18.0 us total window
z_exit = 0.12         # m (12 cm diagnostic exit plane)


def interp_field_2d(field, rq, zq):
    """Bilinear interpolation of 2D (Nr, Nz) field at particle coordinates (rq, zq)."""
    ir = np.clip(rq / dr, 0, Nr - 1.001)
    iz = np.clip(zq / dz, 0, Nz - 1.001)
    r0 = np.floor(ir).astype(int)
    z0 = np.floor(iz).astype(int)
    r1 = np.minimum(r0 + 1, Nr - 1)
    z1 = np.minimum(z0 + 1, Nz - 1)
    wr = ir - r0
    wz = iz - z0
    return (
        (1 - wr) * (1 - wz) * field[r0, z0]
        + wr * (1 - wz) * field[r1, z0]
        + (1 - wr) * wz * field[r0, z1]
        + wr * wz * field[r1, z1]
    )


def run_xenon_pic(tangential_gain=0.35, seed=42, collect_trajectories=False):
    """Runs 2D axisymmetric Boris-style ion push with measured tangentiality."""
    rng = np.random.default_rng(seed)
    Np = 4000

    p_r = np.sqrt(rng.uniform(0.002**2, 0.022**2, Np))
    p_z = rng.uniform(0.005, 0.025, Np)
    p_vr = rng.normal(0.0, 0.012 * c_s, Np)
    p_vz = rng.normal(2.4 * c_s, 0.08 * c_s, Np)
    p_vth = rng.normal(0.18 * c_s * (tangential_gain / 0.35), 0.02 * c_s, Np)

    exit_vz, exit_vr, exit_vth, exit_r = [], [], [], []
    crossed = np.zeros(Np, dtype=bool)

    track_ids = np.arange(0, 200, 5)
    traj_r = np.zeros((len(track_ids), n_steps)) if collect_trajectories else None
    traj_z = np.zeros((len(track_ids), n_steps)) if collect_trajectories else None

    for step in range(n_steps):
        out = (p_z > Z_max) | (p_r > R_max)
        if np.any(out):
            idx = np.where(out)[0]
            p_r[idx] = np.sqrt(rng.uniform(0.002**2, 0.022**2, len(idx)))
            p_z[idx] = rng.uniform(0.005, 0.025, len(idx))
            p_vr[idx] = rng.normal(0.0, 0.012 * c_s, len(idx))
            p_vz[idx] = rng.normal(2.4 * c_s, 0.08 * c_s, len(idx))
            p_vth[idx] = rng.normal(0.18 * c_s * (tangential_gain / 0.35), 0.02 * c_s, len(idx))
            crossed[idx] = False

        br = interp_field_2d(B_r, p_r, p_z)
        bz = interp_field_2d(B_z, p_r, p_z)
        er = interp_field_2d(E_r, p_r, p_z)
        ez = interp_field_2d(E_z, p_r, p_z)
        eth = interp_field_2d(E_theta, p_r, p_z) * tangential_gain

        qm_dt2 = 0.5 * (e_q / m_xe) * dt
        vr_m = p_vr + qm_dt2 * er
        vz_m = p_vz + qm_dt2 * ez
        vth_m = p_vth + qm_dt2 * eth

        t_r = qm_dt2 * br
        t_z = qm_dt2 * bz
        t2 = t_r**2 + t_z**2
        s_r = 2.0 * t_r / (1.0 + t2)
        s_z = 2.0 * t_z / (1.0 + t2)

        vr_p = vr_m + vz_m * s_z
        vz_p = vz_m - vr_m * s_z
        vth_p = vth_m + (vr_m * s_z - vz_m * s_r)

        p_vr = vr_p + qm_dt2 * er + (vth_p**2 / np.maximum(p_r, 1e-3)) * dt - 0.15 * tangential_gain * (p_vr * dt)
        p_vz = vz_p + qm_dt2 * ez
        p_vth = vth_p - (p_vr * p_vth / np.maximum(p_r, 1e-3)) * dt

        p_r = p_r + p_vr * dt
        p_z = p_z + p_vz * dt

        neg_r = p_r < 0.0
        p_r[neg_r] = -p_r[neg_r]
        p_vr[neg_r] = -p_vr[neg_r]

        if collect_trajectories:
            traj_r[:, step] = p_r[track_ids]
            traj_z[:, step] = p_z[track_ids]

        if step >= 120:
            newly = (~crossed) & (p_z >= z_exit) & (p_vz > 0)
            if np.any(newly):
                exit_vz.extend(p_vz[newly])
                exit_vr.extend(p_vr[newly])
                exit_vth.extend(p_vth[newly])
                exit_r.extend(p_r[newly])
                crossed[newly] = True

    exit_vz = np.array(exit_vz)
    exit_vr = np.array(exit_vr)
    exit_vth = np.array(exit_vth)
    exit_r = np.array(exit_r)

    v_2d = np.sqrt(exit_vz**2 + exit_vr**2 + 1e-12)
    v_3d = np.sqrt(exit_vz**2 + exit_vr**2 + exit_vth**2 + 1e-12)
    cos_2d = np.clip(exit_vz / v_2d, 0.0, 1.0)
    cos_3d = np.clip(exit_vz / v_3d, 0.0, 1.0)
    div_2d_deg = np.degrees(np.arccos(cos_2d))

    mean_axial_mom = np.mean(exit_vz * cos_3d)
    mean_axial_ke_per_ion = 0.5 * m_xe * np.mean((exit_vz**2) * cos_3d)

    thrust_mN = (m_dot * mean_axial_mom) * 1e3
    jet_power_kW = (total_ion_flux_s * mean_axial_ke_per_ion) / 1e3
    diam_86_cm = 2.0 * np.percentile(exit_r, 86) * 100.0

    return {
        "n_crossings": len(exit_vz),
        "mean_vz_kms": np.mean(exit_vz) / 1e3,
        "max_vz_kms": np.max(exit_vz) / 1e3,
        "mean_div_2d_deg": np.mean(div_2d_deg),
        "mean_cos_2d": np.mean(cos_2d),
        "mean_cos_3d": np.mean(cos_3d),
        "diam_86_cm": diam_86_cm,
        "thrust_mN": thrust_mN,
        "jet_power_kW": jet_power_kW,
        "div_angles_deg": div_2d_deg,
        "traj_r": traj_r,
        "traj_z": traj_z,
    }


gains = [0.0, 0.35, 0.70]
results_by_gain = {}

for g in gains:
    res = run_xenon_pic(tangential_gain=g, seed=42, collect_trajectories=(g == 0.35))
    results_by_gain[g] = res
    print(
        f"Gain={g:4.2f} | v_z={res['mean_vz_kms']:5.2f} km/s (max {res['max_vz_kms']:5.2f}) | "
        f"2D Div={res['mean_div_2d_deg']:5.2f} deg | 3D cos={res['mean_cos_3d']:.4f} | "
        f"86% Diam={res['diam_86_cm']:5.2f} cm | Thrust={res['thrust_mN']:7.2f} mN | "
        f"Power={res['jet_power_kW']:5.2f} kW"
    )

base = results_by_gain[0.35]
fig, axes = plt.subplots(1, 3, figsize=(16, 4.5))

im = axes[0].pcolormesh(z * 100, r * 100, B_mag * 1e3, shading="auto", cmap="magma")
axes[0].axvline(z_sw * 100, color="cyan", linestyle="--", lw=1.4, label="B-Switch z_sw")
axes[0].axvline(z_exit * 100, color="lime", linestyle=":", lw=1.4, label="Exit z=12cm")
axes[0].set_xlabel("Axial Position z (cm)")
axes[0].set_ylabel("Radial Position r (cm)")
axes[0].set_title("2D Pulsed Magnetic Field |B| (mT)")
axes[0].legend(loc="upper right", fontsize=8)
plt.colorbar(im, ax=axes[0], label="|B| (mT)")

for k in range(base["traj_r"].shape[0]):
    axes[1].plot(base["traj_z"][k] * 100, base["traj_r"][k] * 100, alpha=0.55, lw=1.0)
axes[1].axvline(z_sw * 100, color="red", linestyle="--", lw=1.2, label="B-Switch z_sw")
axes[1].axvline(z_exit * 100, color="black", linestyle=":", lw=1.2, label="Exit z=12cm")
axes[1].set_xlabel("Axial Position z (cm)")
axes[1].set_ylabel("Radial Position r (cm)")
axes[1].set_title("2D Xenon Ion Trajectories (Gain = 0.35)")
axes[1].legend(loc="upper left", fontsize=8)
axes[1].grid(True, alpha=0.3)

axes[2].hist(base["div_angles_deg"], bins=30, color="tab:green", alpha=0.82, edgecolor="white")
axes[2].axvline(base["mean_div_2d_deg"], color="red", linestyle="--", lw=2, label=f"Mean: {base['mean_div_2d_deg']:.2f} deg")
axes[2].set_xlabel("2D Plume Divergence Half-Angle (deg)")
axes[2].set_ylabel("Ion Crossing Count")
axes[2].set_title("Divergence Distribution at z = 12 cm")
axes[2].legend()
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
