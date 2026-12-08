# Communication link simulator
A small reproducible Python demonstration of free-space propagation, a link budget and ideal coherent BPSK error probability.

## Run
```bash
python link_sim.py --distances 100 500 1000 5000
python -m unittest -v
```
Output is CSV for easy plotting or spreadsheet analysis. Parameters include frequency (Hz), transmit power (dBm), antenna gains (dBi), and receiver noise (dBm).

## Model
FSPL = 20 log10(4πdf/c); received power = transmit power + antenna gains − FSPL. For the idealized BPSK calculation, the resulting SNR is treated as Eb/N0. BER is 0.5 erfc(sqrt(Eb/N0 in linear units)).

## Verification
Tests check the 6.02 dB effect of doubling distance, input validity, and antenna-gain sensitivity.

## Scope and provenance
New AI-assisted portfolio demonstration using synthetic inputs and textbook relationships, inspired by communications-engineering coursework. It is not the author's original dissertation code, a measured RF system, or a production design. It excludes fading, interference, coding, bandwidth and receiver-specific effects. 
