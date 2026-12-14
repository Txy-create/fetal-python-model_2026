import matplotlib.pyplot as plt
from Solver import t_bdf, pressures_bdf, volumes_bdf, t_rk45, pressures_rk45, volumes_rk45, t_lsoda, pressures_lsoda, volumes_lsoda
from RK4_test import t_rk4, pressures_rk4, volumes_rk4


NAME = "LV"

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(t_bdf, pressures_bdf[NAME], label="BDF", lw=2.0)
ax.plot(t_rk4, pressures_rk4[NAME], "--", label="RK4", lw=1.5)   # dashed, so an overlap is still visible
ax.plot(t_rk45, pressures_rk45[NAME], "-", label="RK45", lw=1.5)
ax.plot(t_lsoda, pressures_lsoda[NAME], ":", label="LSODA", lw=1.0)
ax.set_xlabel("Time (s)")
ax.set_ylabel("Pressure (mmHg)")
ax.set_title(f"{NAME} Pressure: BDF vs RK4 vs RK45 vs LSODA")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
plt.show()



fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(t_bdf, volumes_bdf[NAME], label="BDF", lw=2.0)
ax.plot(t_rk4, volumes_rk4[NAME], "--", label="RK4", lw=1.5)   # dashed, so an overlap is still visible
ax.plot(t_rk45, volumes_rk45[NAME], "-", label="RK45", lw=1.5)
ax.plot(t_lsoda, volumes_lsoda[NAME],":", label="LSODA", lw=1.0)
ax.set_xlabel("Time (s)")
ax.set_ylabel("Volume (mL)")
ax.set_title(f"{NAME} Volume: BDF vs RK4 vs RK45 vs LSODA")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
plt.show()




