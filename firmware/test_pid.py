from pid import PID


def test_output_proportional():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(setpoint=10, measurement=5, dt=0.1) == 10.0


def test_output_saturates():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-80, out_max=80)
    assert pid.update(setpoint=10, measurement=0, dt=0.1) == 80
    assert pid.update(setpoint=-10, measurement=0, dt=0.1) == -80


def test_integral_anti_windup():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, integral_limit=5.0)
    out = 0.0
    for _ in range(100):
        out = pid.update(setpoint=10, measurement=0, dt=0.1)
    # tanpa anti-windup integral akan 100; dengan batas, keluaran tertahan di 5
    assert out == 5.0
