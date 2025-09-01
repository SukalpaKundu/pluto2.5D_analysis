# PLUTO 2.5D Accretion Disk Analysis with Dask

This repository provides Python tools for analysing **2.5D accretion disk simulations** produced by the **PLUTO code**.
The library demonstrates how to use **Dask** to parallelise snapshot analysis for large datasets.

---

## Repository Structure

```
.
├── Src/
│   └── plutolib.py        # Core analysis functions + PLUTO_SIM2D class
├── example.py             # Example usage: plot accretion rate vs time
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Features

* Compute physical quantities from PLUTO outputs:

  * Mass accretion rate (`mdot`)
  * Angular momentum flux (`jdot`)
  * Magnetic current/torque (`JB`)
  * `PLUTO_SIM2D` class to wrap snapshot analysis.
  * Parallel snapshot evaluation via **Dask (`delayed` + `compute`)**.
  * Example script to generate plots.

---

## Installation

```bash
git clone https://github.com/SukalpaKundu/pluto2.5D_analysis.git
cd pluto2.5D_analysis
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

---

## Usage

Run the example (replace `folder` path with your PLUTO output directory):

```bash
python example.py
```

This computes accretion rates at selected radii, parallelised with Dask, and produces `mdot.png`.

## Requirements

* Python
* numpy
* dask
* plutoplot
* matplotlib

