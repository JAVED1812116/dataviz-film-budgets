"""
Phase 4 (Exercise 11): Quantitative WCAG 2.x contrast ratios and colour-blindness simulations.

Uses the exact WCAG 2.x relative-luminance formula and Machado et al. (2009) full-severity
simulation matrices for Protanopia, Deuteranopia, and Tritanopia (applied in linear RGB).

Run from repository root:
  python3 3-chart-data/check_accessibility.py
"""

def hex_to_srgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4))


def srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def linear_to_srgb(c: float) -> float:
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055


def rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{int(round(max(0.0, min(1.0, v)) * 255)):02X}" for v in rgb)


def rel_luminance(h: str) -> float:
    r, g, b = (srgb_to_linear(c) for c in hex_to_srgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(h1: str, h2: str) -> float:
    l1, l2 = rel_luminance(h1), rel_luminance(h2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


# Machado, Oliveira & Fernandes (2009) severity=1.0 matrices (linear RGB)
CVD_MATRICES = {
    "Protanopia": [
        [0.152286, 1.052583, -0.204868],
        [0.114503, 0.786281,  0.099216],
        [-0.003882, -0.048116, 1.051998],
    ],
    "Deuteranopia": [
        [0.367322, 0.860646, -0.227968],
        [0.280085, 0.672501,  0.047413],
        [-0.011820, 0.042940, 0.968881],
    ],
    "Tritanopia": [
        [1.255528, -0.076749, -0.178779],
        [-0.078411, 0.930809,  0.147602],
        [0.004733,  0.691367,  0.303900],
    ],
}


def simulate_cvd(h: str, mat) -> str:
    lin = [srgb_to_linear(c) for c in hex_to_srgb(h)]
    out_lin = [sum(mat[i][j] * lin[j] for j in range(3)) for i in range(3)]
    out_srgb = tuple(linear_to_srgb(v) for v in out_lin)
    return rgb_to_hex(out_srgb)


def main() -> None:
    white = "#FFFFFF"
    pairs = [
        ("Title & direct data ink (text)", "#14213D", white, 4.5),
        ("Axis labels, ticks, footer (text)", "#3D4C63", white, 4.5),
        ("Primary data blue (marks/bars/lines)", "#1E5AA8", white, 3.0),
        ("Highlight ochre (outliers/mean/ref)", "#8A5A08", white, 4.5),
        ("Neutral grey bars & ref lines", "#5F6C7B", white, 3.0),
        ("Primary blue vs. highlight ochre (adjacent)", "#1E5AA8", "#8A5A08", 3.0),
        ("Decorative gridlines", "#E2E8F0", white, None),
        ("Missing-2025 background band (decorative)", "#EDF2F7", white, None),
    ]

    print("=== WCAG 2.x CONTRAST CHECKS ===")
    for name, fg, bg, thresh in pairs:
        cr = contrast_ratio(fg, bg)
        if thresh is None:
            status = "decorative (not required)"
        else:
            status = "PASS" if cr >= thresh else "FAIL"
        print(f"{name:45s} {fg} on {bg} -> {cr:6.2f}:1 | req={str(thresh):4s} | {status}")

    print("\n=== COLOUR-BLINDNESS SIMULATION (Machado et al. 2009, full severity) ===")
    for kind, mat in CVD_MATRICES.items():
        b_sim = simulate_cvd("#1E5AA8", mat)
        o_sim = simulate_cvd("#8A5A08", mat)
        g_sim = simulate_cvd("#5F6C7B", mat)
        cr_b = contrast_ratio(b_sim, white)
        cr_o = contrast_ratio(o_sim, white)
        cr_g = contrast_ratio(g_sim, white)
        print(
            f"{kind:13s}: Blue->{b_sim} ({cr_b:.2f}:1) | "
            f"Ochre->{o_sim} ({cr_o:.2f}:1) | "
            f"Grey->{g_sim} ({cr_g:.2f}:1)"
        )


if __name__ == "__main__":
    main()
