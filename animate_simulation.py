"""Render two presentation GIFs from the default run and its saved comparisons."""

from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from neutrino_model import EARTH_RADIUS_KM, baseline_km, simulate


RESULTS = Path(__file__).resolve().parent / "results"
FONT_DIR = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
WIDTH, HEIGHT = 1120, 630
PAPER, INK, MUTED = "#FAF8F1", "#172F39", "#4C6570"
TEAL, GOLD, RULE, SEA = "#057F78", "#AB5129", "#CCD8D4", "#DAE9E4"


class Frame:
    """Draw in slide coordinates on a double-resolution canvas."""

    def __init__(self):
        self.image = Image.new("RGB", (WIDTH * 2, HEIGHT * 2), PAPER)
        self.pen = ImageDraw.Draw(self.image)

    def line(self, points, color=RULE, width=1):
        self.pen.line([(round(2*x), round(2*y)) for x, y in points],
                      fill=color, width=2*width)

    def dot(self, x, y, r, fill, outline=None):
        self.pen.ellipse(tuple(round(2*a) for a in (x-r, y-r, x+r, y+r)),
                         fill=fill, outline=outline, width=2)

    def text(self, x, y, value, size=19, color=INK, face="normal", anchor="lm"):
        font = FONTS.get((face, size))
        if font is None:
            names = {"normal": "DejaVuSans", "bold": "DejaVuSans-Bold",
                     "title": "DejaVuSerif"}
            font = ImageFont.truetype(str(FONT_DIR / (names[face] + ".ttf")), 2*size)
            FONTS[face, size] = font
        self.pen.text((2*x, 2*y), value, fill=color, font=font, anchor=anchor)

    def finish(self):
        return self.image.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS).quantize(128)


FONTS = {}


def heading(frame, title, subtitle):
    frame.text(42, 53, title, 39, face="title")
    frame.text(44, 103, subtitle, 21, MUTED)
    frame.line([(44, 137), (1075, 137)])


def flight(c, zenith):
    f = Frame()
    heading(f, "Why are fewer muon neutrinos seen from below?",
            "Follow one arrival direction across the five zenith bins.")
    cx, cy, radius = 226, 360, 132
    f.dot(cx, cy, radius, SEA, MUTED)
    f.text(cx-28, cy+52, "Earth", 22, MUTED, "title", "mm")
    distance = float(baseline_km(c))
    dx, dy = np.sqrt(max(0, 1-c*c)), -c
    detector = (cx, cy-radius)
    source = (cx + radius * distance * dx / EARTH_RADIUS_KM,
              cy-radius + radius * distance * dy / EARTH_RADIUS_KM)
    f.line([source, detector], TEAL, 4)
    f.dot(*source, 6, GOLD)
    f.dot(*detector, 5, INK)
    f.text(cx-10, cy-radius-22, "Super-K", 19, anchor="mm")
    f.dot(56, 530, 5, GOLD)
    f.text(69, 530, "Production at 15 km altitude", 17, MUTED)
    f.text(48, 171, f"Flight distance   {distance:,.0f} km", 22, TEAL, "bold")

    left, right, top, bottom = 485, 1048, 230, 450
    f.text(left, 171, "Multi-GeV muon-like events", 23, face="bold")
    f.text(left, 204, "Events per zenith bin", 17, MUTED)
    y = lambda n: bottom - n / 160 * (bottom-top)
    for tick in (0, 40, 80, 120, 160):
        f.line([(left, y(tick)), (right, y(tick))])
        f.text(left-10, y(tick), str(tick), 15, MUTED, anchor="rm")
    step = (right-left)/5
    current = min(4, max(0, int((c+1)/0.4)))
    for i, row in enumerate(zenith):
        x = left + step*(i+0.5)
        f.line([(x-step/2+2, y(row["no_oscillations"])),
                (x+step/2-2, y(row["no_oscillations"]))], MUTED, 2)
        predicted = y(row["oscillations_neutrino_direction"])
        f.line([(x-step/2+2, predicted), (x+step/2-2, predicted)], TEAL, 4)
        n = row["observed_mu_like"]
        f.line([(x, y(n-np.sqrt(n))), (x, y(n+np.sqrt(n)))], INK, 2)
        f.dot(x, y(n), 5, INK)
        if i == current:
            f.line([(x-step/2+4, bottom+5), (x+step/2-4, bottom+5)], GOLD, 5)
    f.text(left, 477, "−1   Upward", 17, MUTED)
    cursor_x = left + (c+1)*(right-left)/2
    f.dot(cursor_x, bottom+5, 5, GOLD)
    f.text((left+right)/2, 477, "0   Horizon", 17, MUTED, anchor="mm")
    f.text(right, 477, "Downward   +1", 17, MUTED, anchor="rm")
    for x, col, label in [(left, MUTED, "Oscillations off"), (686, TEAL, "On · ν direction")]:
        f.line([(x, 523), (x+22, 523)], col, 3)
        f.text(x+30, 523, label, 17)
    f.dot(916, 523, 5, INK)
    f.text(929, 523, "Super-K data", 17)
    counts = zenith["oscillations_neutrino_direction"]
    up, down = sum(counts[:2]), sum(counts[-2:])
    f.line([(44, 562), (1075, 562)])
    f.text(44, 592, f"Up–down asymmetry    Model  {(up-down)/(up+down):.3f}     •     Super-K  −0.296",
           20, face="bold")
    f.text(1075, 592, "Fukuda et al. · Fig. 3", 17, MUTED, anchor="rm")
    return f.finish()


def scattering(n, groups):
    f = Frame()
    heading(f, "How well does the muon remember the direction?",
            "Align the incoming neutrinos. Each ray adds one simulated muon at its sampled deflection angle.")
    f.line([(558, 158), (558, 548)])
    for index, (row, angles) in enumerate(groups):
        left = 48 + 548*index
        cx, cy = left+220, 352
        f.text(left, 177, f'{row["p_low_gev_c"]:g}–{row["p_high_gev_c"]:g} GeV/c', 27, face="bold")
        f.text(left, 210, "Outgoing muon momentum", 17, MUTED)
        f.line([(cx-135, cy), (cx+135, cy)], RULE)
        f.line([(cx, cy+115), (cx, cy-113)], INK, 2)
        f.line([(cx-5, cy-103), (cx, cy-114), (cx+5, cy-103)], INK, 2)
        f.text(cx+36, cy-115, "ν direction", 16, INK)
        for j, theta in enumerate(angles[:n]):
            tip = (cx+105*np.sin(theta), cy-105*np.cos(theta))
            color = TEAL if j == n-1 else "#6BA7A1"
            f.line([(cx, cy), tip], color, 4 if j == n-1 else 2)
            if j == n-1:
                f.dot(*tip, 4, TEAL)
        f.dot(cx, cy, 5, INK)
        f.text(left, 489, "Asymmetry across the full bin", 17, MUTED)
        f.text(left, 526, f'ν direction  {row["oscillations_neutrino_direction"]:.3f}', 20, face="bold")
        f.text(left+240, 526, f'μ direction  {row["oscillations_muon_direction"]:.3f}', 20, TEAL, "bold")
    f.line([(44, 562), (1075, 562)])
    f.text(44, 591, "Angles shown in one plane. Left and right are illustrative.", 18, MUTED)
    f.text(1075, 591, "Fukuda et al. · Fig. 1", 17, MUTED, anchor="rm")
    return f.finish()


def save(name, frames, durations):
    frames[0].save(RESULTS / name, save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, disposal=1, optimize=False)


def main():
    zenith, momentum = [np.genfromtxt(RESULTS / name, delimiter=",", names=True)
                        for name in ("zenith.csv", "momentum.csv")]
    directions = np.linspace(1, -1, 61)
    save("neutrino_flight.gif", [flight(c, zenith) for c in directions],
         [1000] + [100]*59 + [2500])
    events = simulate(400_000, seed=2026)
    rng = np.random.default_rng(17)
    groups = []
    for row in momentum[[0, -1]]:
        selected = ((row["p_low_gev_c"] <= events.muon_momentum_gev_c) &
                    (events.muon_momentum_gev_c < row["p_high_gev_c"]))
        # Draw unique kinematics from one hemisphere; the other is its mirrored copy.
        selected &= events.neutrino_cos_zenith >= 0
        samples = rng.choice(events.deflection_deg[selected], size=32, replace=False)
        groups.append((row, np.deg2rad(samples) * rng.choice([-1, 1], size=32)))
    save("muon_scattering.gif", [scattering(n, groups) for n in range(33)],
         [900] + [180]*31 + [2600])


if __name__ == "__main__":
    main()
