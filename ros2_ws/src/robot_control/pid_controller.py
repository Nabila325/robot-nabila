"""PID speed controller simulation for a DC motor."""

from dataclasses import dataclass
import argparse


@dataclass
class PIDController:
    kp: float
    ki: float
    kd: float
    output_min: float = 0.0
    output_max: float = 100.0
    integral_min: float = -100.0
    integral_max: float = 100.0
    anti_windup: bool = True

    def __post_init__(self):
        if self.output_min >= self.output_max:
            raise ValueError("output_min must be smaller than output_max")
        if self.integral_min > self.integral_max:
            raise ValueError("integral_min must not exceed integral_max")
        self.integral = 0.0
        self.previous_error = None

    def reset(self):
        """Reset internal controller state."""
        self.integral = 0.0
        self.previous_error = None

    def update(self, setpoint: float, measurement: float, dt: float) -> float:
        """Calculate a saturated PID output for one time step."""
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = setpoint - measurement
        derivative = 0.0
        if self.previous_error is not None:
            derivative = (error - self.previous_error) / dt

        candidate_integral = self.integral + error * dt
        candidate_integral = max(
            self.integral_min, min(self.integral_max, candidate_integral)
        )

        raw_candidate = (
            self.kp * error
            + self.ki * candidate_integral
            + self.kd * derivative
        )
        saturated_candidate = max(
            self.output_min, min(self.output_max, raw_candidate)
        )

        # Conditional integration: do not integrate further when saturation
        # and error would drive the output even farther into saturation.
        if self.anti_windup:
            pushing_high = raw_candidate > self.output_max and error > 0
            pushing_low = raw_candidate < self.output_min and error < 0
            if not (pushing_high or pushing_low):
                self.integral = candidate_integral
        else:
            self.integral = candidate_integral

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )
        output = max(self.output_min, min(self.output_max, output))
        self.previous_error = error
        return output


def simulate_motor(controller: PIDController, setpoint: float,
                   duration: float = 5.0, dt: float = 0.1):
    """Simple first-order motor model; returns (time, speed, control) rows."""
    speed = 0.0
    rows = []
    steps = int(duration / dt)

    for step in range(steps):
        control = controller.update(setpoint, speed, dt)
        # Simplified motor response: speed approaches 1.2 * control.
        speed += (1.2 * control - speed) * min(dt / 0.5, 1.0)
        rows.append((round((step + 1) * dt, 3), speed, control))

    return rows


def main():
    parser = argparse.ArgumentParser(description="DC motor PID simulation")
    parser.add_argument("--simulate", action="store_true",
                        help="run a five-second motor simulation")
    args = parser.parse_args()

    pid = PIDController(
        kp=1.2, ki=0.8, kd=0.05,
        output_min=0.0, output_max=100.0,
        integral_min=-50.0, integral_max=50.0,
        anti_windup=True,
    )

    if args.simulate:
        print("time(s)\tspeed\tcontrol")
        for time_s, speed, control in simulate_motor(pid, 80.0):
            print(f"{time_s:.1f}\t{speed:.2f}\t{control:.2f}")
    else:
        print("=== PID Speed Controller ===")
        try:
            setpoint = float(input("Masukkan setpoint kecepatan: "))
            measurement = float(input("Masukkan kecepatan aktual: "))
            dt = float(input("Masukkan dt (detik, contoh 0.1): "))
            output = pid.update(setpoint, measurement, dt)
            print(f"Error       : {setpoint - measurement:.2f}")
            print(f"Output PID  : {output:.2f}%")
        except ValueError as exc:
            print(f"Input tidak valid: {exc}")


if __name__ == "__main__":
    main()
