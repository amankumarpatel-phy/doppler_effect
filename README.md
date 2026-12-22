# Doppler Effect — Wavefront Laboratory

An interactive Streamlit simulation for teaching the **classical Doppler effect** with a moving source and a moving observer.

## Features

- Live 2D wavefront simulation with Play/Pause, Reset, and a simulation-time scrubber.
- Independent controls for source speed, observer speed, and each direction of motion.
- Three preset propagation media (air, water, and steel), plus custom wave speed.
- Live calculation of observed frequency, forward wavefront spacing, and frequency shift.
- A response curve showing how the observed frequency varies with source speed.
- Explanatory notes covering the physical model and its assumptions.
- Fixed viewport footer: **Made by Aman Kumar Patel**.

## Physics model

For classical sound waves in a stationary medium,

\[
f_{\mathrm{obs}} = f_0 \frac{c + v_o}{c - v_s}
\]

where signed radial velocities are positive when each body moves towards the other. The wavefront view is normalized to the wavelength emitted by a stationary source, \(\lambda_0=c/f_0\). The forward wavefront spacing is \(\lambda=\lambda_0(1-v_s/c)\); observer motion changes the rate of wavefront encounters, not the spacing of wavefronts in the stationary medium.

The wavefront plot is a finite-time spatial snapshot, while the frequency readout uses the steady-state Doppler relation. This is a classical, subsonic model; it does not model relativistic light Doppler shift, shock waves, or supersonic motion.

## Run locally

Python 3.9+ is recommended.

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL printed by Streamlit (usually http://localhost:8501).

## Deploy with Streamlit Community Cloud

1. Sign in to Streamlit Community Cloud with GitHub.
2. Select **Create app** and choose this repository.
3. Set the branch to `main` and the main file path to `app.py`.
4. Deploy.

## Project files

- `app.py` — simulation and interface.
- `requirements.txt` — Python dependencies, including the animation refresh helper.

---

Made by **Aman Kumar Patel**
