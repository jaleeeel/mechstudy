import sympy as sp

from core.subject_page import render_subject_page


F, r, M, u, a, t, v, m, g, W = sp.symbols("F r M u a t v m g W")

EXAMPLES = [
    {
        "problem": "A 250 N force acts perpendicular to a 0.4 m lever arm. Find the moment.",
        "equation": sp.Eq(M, F * r),
        "unknown": M,
        "givens": [(F, 250, "N"), (r, 0.4, "m")],
        "result_unit": "newton * meter",
    },
    {
        "problem": "A body starts at 3 m/s and accelerates at 2 m/s² for 5 s. Find its final speed.",
        "equation": sp.Eq(v, u + a * t),
        "unknown": v,
        "givens": [(u, 3, "m/s"), (a, 2, "m/s²"), (t, 5, "s")],
        "result_unit": "meter / second",
    },
    {
        "problem": "Find the weight of a 12 kg object using g = 9.81 m/s².",
        "equation": sp.Eq(W, m * g),
        "unknown": W,
        "givens": [(m, 12, "kg"), (g, 9.81, "m/s²")],
        "result_unit": "newton",
    },
]

render_subject_page("Engineering Mechanics", EXAMPLES)
