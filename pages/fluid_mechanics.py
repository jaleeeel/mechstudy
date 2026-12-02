import sympy as sp

from core.subject_page import render_subject_page


Q, A, velocity, rho, g, h, p, p1, p2, v1, v2 = sp.symbols(
    "Q A velocity rho g h p p_1 p_2 v_1 v_2"
)

EXAMPLES = [
    {
        "problem": "Water flows at 2.5 m/s through a pipe with cross-sectional area 0.02 m². Find the volumetric flow rate.",
        "equation": sp.Eq(Q, A * velocity),
        "unknown": Q,
        "givens": [(A, 0.02, "m²"), (velocity, 2.5, "m/s")],
        "result_unit": "meter ** 3 / second",
    },
    {
        "problem": "Find the gauge pressure 4 m below the surface of water. Use ρ = 1000 kg/m³ and g = 9.81 m/s².",
        "equation": sp.Eq(p, rho * g * h),
        "unknown": p,
        "givens": [(rho, 1000, "kg/m³"), (g, 9.81, "m/s²"), (h, 4, "m")],
        "result_unit": "pascal",
    },
    {
        "problem": "At the same elevation, water has p₁ = 120 kPa, v₁ = 2 m/s, and v₂ = 5 m/s. Find p₂ using Bernoulli's equation (ρ = 1000 kg/m³).",
        "equation": sp.Eq(p1 + rho * v1**2 / 2, p2 + rho * v2**2 / 2),
        "unknown": p2,
        "givens": [(p1, 120000, "Pa"), (rho, 1000, "kg/m³"), (v1, 2, "m/s"), (v2, 5, "m/s")],
        "result_unit": "pascal",
    },
]

render_subject_page("Fluid Mechanics", EXAMPLES)
