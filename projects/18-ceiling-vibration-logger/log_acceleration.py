"""Capture ADXL355 samples over USB and plot the recorded CSV."""

import argparse
import csv
from math import isfinite
from pathlib import Path
from statistics import median
import sys
from time import monotonic

import serial


BAUD = 230400
COUNTS_PER_G = 256_000  # Nominal sensitivity at the firmware's ±2 g setting.
CSV_FIELDS = ("elapsed_s", "uptime_us", "x_g", "y_g", "z_g")
SERIAL_HEADER = b"uptime_us,x_counts,y_counts,z_counts"
MAX_LINE_BYTES = 128
IDLE_TIMEOUT_S = 5


def parse_sample(line):
    """Return one validated timestamp and three signed 20-bit readings."""
    fields = line.strip().split(b",")
    if len(fields) != 4:
        return None
    try:
        uptime, x, y, z = map(int, fields)
    except ValueError:
        return None
    if not 0 <= uptime < 2**63 or any(
        not -524_288 <= axis <= 524_287 for axis in (x, y, z)
    ):
        return None
    return uptime, x, y, z


def record(port, destination, seconds):
    samples = gaps = skipped = 0
    start = previous = None
    discarding_line = False

    with serial.Serial(port, BAUD, timeout=0.25) as device:
        with destination.open("x", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(CSV_FIELDS)
            last_sample_at = monotonic()
            stop_at = None

            try:
                while stop_at is None or monotonic() < stop_at:
                    if monotonic() - last_sample_at >= IDLE_TIMEOUT_S:
                        raise ValueError("No valid samples for 5 seconds. Check the port and sensor wiring.")
                    line = device.readline(MAX_LINE_BYTES)
                    if not line:
                        continue
                    if not line.endswith(b"\n"):
                        discarding_line = True
                        continue
                    if discarding_line:
                        skipped += 1
                        discarding_line = False
                        continue
                    if line.strip() == SERIAL_HEADER or line.startswith(b"#"):
                        continue
                    sample = parse_sample(line)
                    if sample is None:
                        skipped += 1
                        continue

                    uptime, x, y, z = sample
                    if previous is not None and uptime <= previous:
                        raise ValueError("Device time restarted. Partial CSV kept. Start a new capture.")
                    if previous is not None and uptime - previous > 3_000:
                        gaps += 1
                    if start is None:
                        start = uptime
                        stop_at = monotonic() + seconds
                    writer.writerow([
                        f"{(uptime - start) / 1_000_000:.6f}", uptime,
                        *(f"{axis / COUNTS_PER_G:.9f}" for axis in (x, y, z)),
                    ])
                    samples += 1
                    previous = uptime
                    last_sample_at = monotonic()
            except KeyboardInterrupt:
                print("Capture stopped early.")

    if not samples:
        raise ValueError("No samples captured.")
    print(f"Saved {samples} samples to {destination} ({gaps} timing gaps, {skipped} skipped lines).")


def plot(source, destination):
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    with source.open(encoding="utf-8", newline="") as capture:
        rows = csv.DictReader(capture)
        if rows.fieldnames != list(CSV_FIELDS):
            raise ValueError("Expected a CSV created by the record command.")
        times = []
        traces = [[], [], []]
        for row in rows:
            t, x, y, z = (float(row[field] or "") for field in ("elapsed_s", "x_g", "y_g", "z_g"))
            if not all(isfinite(value) for value in (t, x, y, z)):
                raise ValueError("CSV contains a non-finite sample.")
            times.append(t)
            for trace, sample in zip(traces, (x, y, z)):
                trace.append(sample)

    if not times:
        raise ValueError("CSV contains no samples.")

    figure, axes = plt.subplots(3, 1, sharex=True, figsize=(10, 6), layout="constrained")
    for axis, label, trace in zip(axes, "XYZ", traces):
        baseline = median(trace)
        axis.plot(times, [(sample - baseline) * 1000 for sample in trace], linewidth=0.7)
        axis.set_ylabel(f"{label} (mg)")
        axis.grid(alpha=0.25)
    axes[-1].set_xlabel("Time since first sample (s)")
    figure.suptitle("Ceiling acceleration relative to each axis median")
    try:
        with destination.open("xb") as image:
            figure.savefig(image, format="png", dpi=150)
    finally:
        plt.close(figure)
    print(f"Saved plot to {destination}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    capture = commands.add_parser("record", help="Capture USB serial data to a new CSV")
    capture.add_argument("port", help="Serial port, such as /dev/cu.usbserial-0001 or COM5")
    capture.add_argument("output", type=Path)
    capture.add_argument("--seconds", type=int, default=30, help="Capture length (default 30)")
    chart = commands.add_parser("plot", help="Plot a recorded CSV to a new PNG")
    chart.add_argument("input", type=Path)
    chart.add_argument("output", type=Path)
    args = parser.parse_args()

    try:
        if args.command == "record":
            if args.seconds <= 0:
                parser.error("--seconds must be a positive integer")
            record(args.port, args.output, args.seconds)
        else:
            plot(args.input, args.output)
    except (OSError, ValueError, csv.Error) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
