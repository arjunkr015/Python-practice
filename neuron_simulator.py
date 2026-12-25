import matplotlib.pyplot as plt # type: ignore

# Typical textbook values for a simplified neuron
V_REST = -70.0       # resting potential (mV)
V_THRESHOLD = -55.0  # a spike happens at this voltage (mV)
V_RESET = -75.0      # voltage just after a spike (mV)
TAU = 10.0           # membrane time constant (ms)
RESISTANCE = 10.0    # membrane resistance (megaohm)
REFRACTORY = 2.0     # rest period after a spike (ms)
DT = 0.1             # time step (ms)
DURATION = 200.0     # total simulated time (ms)


def simulate(current: float) -> tuple[list[float], list[float], list[float]]:
    """Return times, voltages and spike times for a constant current (nA)."""
    voltage = V_REST
    wait_steps = 0
    times, voltages, spikes = [], [], []

    for step in range(int(DURATION / DT)):
        time = step * DT
        if wait_steps > 0:
            wait_steps -= 1
        else:
            # Euler method: new value = old value + rate of change * time step
            change = (-(voltage - V_REST) + RESISTANCE * current) / TAU
            voltage += change * DT
            if voltage >= V_THRESHOLD:
                spikes.append(time)
                voltage = V_RESET
                wait_steps = round(REFRACTORY / DT)
        times.append(time)
        voltages.append(voltage)

    return times, voltages, spikes


def ask_current() -> float:
    """Keep asking until the user types a current from 0 to 10 nA."""
    while True:
        try:
            current = float(input("Input current in nA (0-10, try 2): "))
        except ValueError:
            print("Please type a number.")
            continue
        if 0 <= current <= 10:
            return current
        print("Current must be between 0 and 10.")


def main() -> None:
    """Run one simulation and plot the result."""
    current = ask_current()
    times, voltages, spikes = simulate(current)

    rate = len(spikes) / (DURATION / 1000)
    print(f"Spikes: {len(spikes)}")
    print(f"Firing rate: {rate:.0f} Hz")

    plt.plot(times, voltages, label="Membrane voltage")
    plt.axhline(V_THRESHOLD, color="red", linestyle="--", label="Threshold")
    plt.title(f"Neuron with {current} nA input: {len(spikes)} spikes")
    plt.xlabel("Time (ms)")
    plt.ylabel("Voltage (mV)")
    plt.legend(loc="upper right")
    plt.show()


if __name__ == "__main__":
    main()