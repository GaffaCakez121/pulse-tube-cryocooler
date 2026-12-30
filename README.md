# Pulse-tube cryocooler thermodynamics

<!-- navigation -->
[Interactive case study](https://javidgaffar.com/#cryo) · [Full portfolio PDF](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf) · [All eight projects](https://github.com/javidgaffar)
<!-- /navigation -->

Across cycles 20–29, the piston input varied by just 0.12% of its mean while cold-wall heat extraction rose 15.5%. Acoustic repeatability hid a thermal transient.

[Portfolio pages 32–36](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=32) · [Standalone study](study.pdf) · [Ten cycle energy budgets](cycle_budget.csv)

![Pulse-tube cryocooler | Cycle energy budgets](assets/technical/cycles.png)

## Reading the data

The D8 cycle table is extracted from the corrected 30-cycle case. Do not multiply the already scaled integrated rates by 72 again.

## Scope and limitations

Full-cylinder equivalent power uses the 5° wedge scale factor of 72. A complete energy balance is still required.

## Reproduce the check

Measure the spread in acoustic input and the change in cold-side heat extraction across ten cycles.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py
```

## Supporting material

- [signals (png)](assets/technical/signals.png)
- [grid (png)](assets/technical/grid.png)
- [reversal (png)](assets/technical/reversal.png)
- [temperature (png)](assets/technical/temperature.png)
- [signals (mp4)](assets/technical/signals.mp4)
- [Javid Gaffar Cryocooler CFD (pdf)](assets/technical/Javid-Gaffar-Cryocooler-CFD.pdf)
