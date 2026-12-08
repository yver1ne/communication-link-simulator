"""Educational free-space BPSK link model; no measured or proprietary data."""
import argparse
import csv
import math
import sys

def link(distance_m, frequency_hz, power_dbm, tx_gain_dbi, rx_gain_dbi, noise_dbm):
    if distance_m <= 0 or frequency_hz <= 0:
        raise ValueError("Distance and frequency must be positive")
    fspl = 20 * math.log10(4 * math.pi * distance_m * frequency_hz / 299792458)
    received = power_dbm + tx_gain_dbi + rx_gain_dbi - fspl
    snr = received - noise_dbm
    # Assumes the SNR input represents Eb/N0 for coherent uncoded BPSK.
    ber = 0.5 * math.erfc(math.sqrt(10 ** (snr / 10)))
    return fspl, received, snr, ber

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--distances", nargs="+", type=float, default=[100, 500, 1000, 5000])
    p.add_argument("--frequency", type=float, default=2.4e9)
    p.add_argument("--power", type=float, default=10)
    p.add_argument("--tx-gain", type=float, default=0)
    p.add_argument("--rx-gain", type=float, default=0)
    p.add_argument("--noise", type=float, default=-90)
    a = p.parse_args()
    w = csv.writer(sys.stdout)
    w.writerow(["distance_m", "path_loss_db", "rx_dbm", "snr_db", "ber"])
    for d in a.distances:
        w.writerow([d, *[f"{v:.8g}" for v in link(d, a.frequency, a.power, a.tx_gain, a.rx_gain, a.noise)]])

if __name__ == "__main__":
    main()
