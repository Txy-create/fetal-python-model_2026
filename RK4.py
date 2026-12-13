# Simple explicit RK4 method to present how the system is working
import numpy as np

class ExplicitRK4:
    """
    A hand-coded, fixed-step explicit 4th-order Runge-Kutta solver.
    """
    def __init__(self, rtol=None, atol=None):
        pass

    def solve(self, rhs_func, t0, t_end, y0, max_step=1e-4):
        t = t0
        y = y0.astype(float).copy()

        t_list = [t]
        y_list = [y.copy()]

        h = max_step
        n_steps = 0

        # We use a while loop to respect the max_step size
        while t < t_end:
            if t + h > t_end:
                h = t_end - t

            # RK4 Stages
            k1 = rhs_func(t, y)
            k2 = rhs_func(t + h / 2.0, y + h / 2.0 * k1)
            k3 = rhs_func(t + h / 2.0, y + h / 2.0 * k2)
            k4 = rhs_func(t + h, y + h * k3)

            # Update step
            y = y + (h / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
            t += h

            t_list.append(t)
            y_list.append(y.copy())
            n_steps += 1

        # Mock SciPy OdeResult object
        class MockSol:
            pass

        sol = MockSol()
        sol.t = np.array(t_list)
        sol.y = np.array(y_list).T
        sol.success = True
        sol.status = 0
        sol.message = "Finished"

        # Linear interpolant for pressure post-processing
        class MockInterpolant:
            def __init__(self, t_arr, y_arr):
                self.t_arr, self.y_arr = t_arr, y_arr

            def __call__(self, t_eval):
                if np.isscalar(t_eval):
                    return np.array([np.interp(t_eval, self.t_arr, row) for row in self.y_arr])
                return np.array([np.interp(t_eval, self.t_arr, row) for row in self.y_arr])

        sol.sol = MockInterpolant(sol.t, sol.y)

        return sol


