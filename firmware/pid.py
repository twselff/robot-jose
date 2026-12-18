"""Kendali PID sederhana untuk robot jose (low level control)."""


class PID:
    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0, integral_limit=50.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.integral_limit = integral_limit
        self._integral = 0.0
        self._prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        self._integral += error * dt
        # anti-windup: batasi integrator agar tidak membengkak
        self._integral = max(-self.integral_limit, min(self.integral_limit, self._integral))
        derivative = (error - self._prev_error) / dt if dt > 0 else 0.0
        self._prev_error = error
        output = self.kp * error + self.ki * self._integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, output))
