# Using RK4 for the system

import numpy as np
import RK4
from Solver import rhs, compartments, order, scaling, connections, idx, VALVES, EPS, V0_init, build_p0_alpha

# Import all the parameters
comps = [compartments[name] for name in order]
resistive, inertial = scaling(connections, 1000, 10000, 20)
n, m = len(comps), len(inertial)

V0 = np.array([V0_init[name] for name in order], dtype=float)
Q0 = np.zeros(m, dtype=float)
_y0 = np.concatenate([V0, Q0])

T_START, T_END = 0.0, 1.0
rhs_lambda = lambda tt, yy: rhs(tt, yy, comps, connections, idx, VALVES, EPS)

solver = RK4.ExplicitRK4()

sol = solver.solve(rhs_lambda, t0=T_START, t_end=T_END, y0=_y0, max_step=1e-5) # has a very small time step for this method

t_rk4 = sol.t
Y = sol.y


def compute_pressures(t, yfull):
    V = yfull[:n]
    p0, alpha = build_p0_alpha(t, V, comps)
    dy = rhs(t, yfull, comps, connections, idx, VALVES, EPS)
    dV = dy[:n]
    return p0 + alpha * dV
pressures_rk4 = {name: np.zeros_like(t_rk4) for name in order}


for k, tk in enumerate(t_rk4):
    yk = Y[:, k]
    pk = compute_pressures(tk, yk)
    for name, i in idx.items():
        pressures_rk4[name][k] = pk[i]

volumes_rk4 = {name: Y[idx[name], :] for name in order}

