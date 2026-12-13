# Auxiliary two-stage simulation

This independent exercise uses a power-law spectrum and paired events. For the analysis in the [final presentation](output/pdf/Aula_22.pdf), see the [atmospheric neutrino study](ESTUDIO.md).

The first stage follows atmospheric muon neutrinos through Earth and compares their zenith distribution with Figure 3 of [Fukuda et al. (1998)](data/fukuda_evidence_for_atmospheric_neutrinos.pdf). The second uses the same events to show how scattering at the interaction changes the asymmetry measured with outgoing muons in Figure 1.

## Run the simulation

With the [project environment](README.md) ready, run the following in PowerShell.

```powershell
.\.venv\Scripts\python.exe .\run_simulation.py
```

To set up a fresh environment with Python 3.13 and `uv`, run these once before the command above.

```powershell
uv venv --python 3.13
uv pip install -r requirements.txt
```

The default run uses 400,000 events and seed 2026. The CLI accepts `--events` (an even count), `--seed`, `--delta-m2` in eV², `--mixing` for sin²(2θ), and `--spectral-index`. To set the mixing to zero and save the comparison in its own directory, run the following.

```powershell
.\.venv\Scripts\python.exe .\run_simulation.py --mixing 0 --output-dir results_no_oscillations
```

## Results

The default run writes the zenith plot and counts to `results/zenith.png` and `results/zenith.csv`. The momentum plot and binned asymmetries go to `results/momentum.png` and `results/momentum.csv`. These files are generated locally.

**Figure 3.** Summing the fully and partially contained muon-like points gives 139 upward and 256 downward events. The central horizon bin is excluded. This gives $A=-0.2962$ with a counting error of 0.0481, recovering the published $-0.296\pm0.048$ (stat.) $\pm0.010$ (syst.). The electron-like control gives $-0.036\pm0.067$ (stat.). The toy model gives $A=0$ with oscillations off and $-0.339$ with oscillations on using the neutrino direction. Using the outgoing muon gives $-0.330$. The oscillated zenith curve predicts about 102 events in the horizon bin, where Super-K observed 136. [Asymmetry definition and measurement](https://arxiv.org/pdf/hep-ex/9807003#page=4) · [Figure 3](https://arxiv.org/pdf/hep-ex/9807003#page=8)

**Figure 1.** In the 0.20–0.25 GeV/$c$ bin, the toy asymmetry changes from $-0.301$ using the neutrino to $-0.017$ using the muon. In the 2.5–10 GeV/$c$ bin it changes from $-0.368$ to $-0.361$. The muon direction carries more of the original signal at higher momentum. The comparison is qualitative. For example, in the 0.25–0.40 GeV/$c$ bin the toy predicts $-0.101$ with the muon direction and the digitized point is $+0.022\pm0.066$. [Figure 1](https://arxiv.org/pdf/hep-ex/9807003#page=7)

## How the model works

1. Draw neutrino energies over 0.25–100 GeV from an assumed effective event spectrum $dN/dE_\nu\propto E_\nu^{-2}$. Draw isotropic directions in mirrored pairs that share the same energy and muon kinematics. This enforces up–down symmetry before oscillations.
2. Place the detector on a spherical Earth with radius $R=6371$ km and production at height $h=15$ km. With zenith cosine $c_\nu<0$ for upward directions, the distance is $L=\sqrt{R^2c_\nu^2+2Rh+h^2}-Rc_\nu$. Vertically downward and upward baselines are 15 km and 12,757 km.
3. Use unit weight for the no-oscillation prediction and $P_{\mu\mu}=1-\sin^2(2\theta)\sin^2(1.267\,\Delta m^2 L/E_\nu)$ for the oscillated prediction. Distances are in km, $E_\nu$ is in GeV, and $\Delta m^2$ is in eV². The defaults are the paper's two-flavor $\nu_\mu\leftrightarrow\nu_\tau$ best fit, $\sin^2(2\theta)=1$ and $\Delta m^2=2.2\times10^{-3}$ eV².
4. Draw the muon kinetic energy as a fraction of $E_\nu-m_\mu$, with the fraction drawn from $\mathrm{Beta}(3,2)$. Convert kinetic energy to $p_\mu$ using the muon mass. Draw the scattering angle as $2\bar\alpha(p_\mu)$ times a $\mathrm{Beta}(2,2)$ variate, giving mean $\bar\alpha$. The mean follows a power law through $55^\circ$ at 0.4 GeV/$c$ and $20^\circ$ at 1.5 GeV/$c$, with a cap of $90^\circ$. A uniform azimuth around the incoming direction sets the resulting muon zenith cosine.
5. Compute $A=(U-D)/(U+D)$ with upward cosine below −0.2 and downward cosine above 0.2. Within each momentum bin the survival weights stay fixed when switching from neutrino to muon zenith. This isolates the effect of the scattering angle.

The multi-GeV selection uses $p_\mu\geq1.4$ GeV/$c$ as a proxy for the visible-energy selection. All simulated zenith curves share the same scale, fixed to the Table I no-oscillation total $295.7+371.6=667.3$. The momentum plot compares the inclusive toy with the fully contained data points. Partially contained events contribute to the Figure 3 benchmark and have no assigned momentum in Figure 1. The toy uses perfect reconstruction of the outgoing muon and a phenomenological interaction model. Detector acceptance, containment and geomagnetic effects are outside the model. [Table I and event definitions](https://arxiv.org/pdf/hep-ex/9807003#page=3) · [Figure 1](https://arxiv.org/pdf/hep-ex/9807003#page=7)

## Source data

- The [Figure 3 CSV](data/figure3_multi_gev.csv) records the marker heights from the vector PDF, calibrated to the count axes and rounded to whole events. The four component totals are 230, 301, 145 and 145, including the horizon bin. The plotted count errors are $\sqrt{N}$. [Figure 3](https://arxiv.org/pdf/hep-ex/9807003#page=8)
- The [Figure 1 CSV](data/figure1_fc_mu.csv) records the six fully contained muon-like marker positions and vertical bars using the log momentum axis and linear asymmetry axis. Horizontal bars identify approximate momentum bin edges. The output CSV adds the simulated asymmetries and means of the generated parent energies and deflection angles before oscillation weighting. [Figure 1](https://arxiv.org/pdf/hep-ex/9807003#page=7)

## Verify the model

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```
