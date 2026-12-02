import sympy as sp

from core.subject_page import render_subject_page


sigma, F, A, E, epsilon, delta_L, L = sp.symbols("sigma F A E epsilon delta_L L")

EXAMPLES = [
    {
        "problem": "A 12 kN axial load acts on a bar with a cross-sectional area of 300 mm². Find normal stress.",
        "equation": sp.Eq(sigma, F / A),
        "unknown": sigma,
        "givens": [(F, 12000, "N"), (A, 300, "mm²")],
        "result_unit": "megapascal",
    },
    {
        "problem": "A 2 m rod elongates by 1.2 mm. Find its normal strain.",
        "equation": sp.Eq(epsilon, delta_L / L),
        "unknown": epsilon,
        "givens": [(delta_L, 0.0012, "m"), (L, 2, "m")],
        "result_unit": "dimensionless",
    },
    {
        "problem": "A steel specimen has stress 150 MPa and Young's modulus 200 GPa. Find its elastic strain.",
        "equation": sp.Eq(sigma, E * epsilon),
        "unknown": epsilon,
        "givens": [(sigma, 150, "MPa"), (E, 200000, "MPa")],
        "result_unit": "dimensionless",
    },
]

render_subject_page("Strength of Materials", EXAMPLES)
