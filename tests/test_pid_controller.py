import pytest

from ros2_ws.src.robot_control.pid_controller import PIDController, simulate_motor


def test_proportional_output():
    pid = PIDController(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(setpoint=10, measurement=7, dt=0.1) == pytest.approx(6.0)


def test_output_is_saturated_at_maximum():
    pid = PIDController(kp=10.0, ki=0.0, kd=0.0, output_max=100.0)
    assert pid.update(setpoint=50, measurement=0, dt=0.1) == 100.0


def test_invalid_dt_raises_error():
    pid = PIDController(kp=1.0, ki=0.0, kd=0.0)
    with pytest.raises(ValueError):
        pid.update(setpoint=10, measurement=0, dt=0)


def test_reset_clears_integral_and_previous_error():
    pid = PIDController(kp=1.0, ki=1.0, kd=0.0)
    pid.update(setpoint=10, measurement=0, dt=0.1)
    pid.reset()
    assert pid.integral == 0.0
    assert pid.previous_error is None


def test_anti_windup_prevents_integral_growth_during_high_saturation():
    pid = PIDController(
        kp=10.0, ki=1.0, kd=0.0,
        output_min=0.0, output_max=100.0,
        integral_min=-1000.0, integral_max=1000.0,
        anti_windup=True,
    )
    for _ in range(20):
        pid.update(setpoint=100, measurement=0, dt=1.0)
    assert pid.integral == 0.0


def test_motor_simulation_returns_rows():
    pid = PIDController(kp=1.0, ki=0.1, kd=0.0)
    rows = simulate_motor(pid, setpoint=20, duration=1.0, dt=0.1)
    assert len(rows) == 10
    assert rows[-1][1] > 0
