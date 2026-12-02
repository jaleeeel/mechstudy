import sympy as sp

from core.subject_page import render_subject_page


Q, m, cp, delta_T, P, V, R, T, eta, W, Q_in = sp.symbols(
    "Q m c_p delta_T P V R T eta W Q_in"
)

EXAMPLES = [
    {
        "problem": "Heat 2 kg of water by 15 K. Use cₚ = 4.18 kJ/(kg·K) to find the heat transfer.",
        "equation": sp.Eq(Q, m * cp * delta_T),
        "unknown": Q,
        "givens": [(m, 2, "kg"), (cp, 4.18, "kJ/(kg·K)"), (delta_T, 15, "K")],
        "result_unit": "kilojoule",
    },
    {
        "problem": "Find the pressure of 1 mol of ideal gas at 300 K in a 0.025 m³ container. Use R = 8.314 J/(mol·K).",
        "equation": sp.Eq(P * V, m * R * T),
        "unknown": P,
        "givens": [(m, 1, "mol"), (R, 8.314, "J/(mol·K)"), (T, 300, "K"), (V, 0.025, "m³")],
        "result_unit": "pascal",
    },
    {
        "problem": "A heat engine produces 400 kJ of work while receiving 1000 kJ of heat. Find its thermal efficiency.",
        "equation": sp.Eq(eta, W / Q_in),
        "unknown": eta,
        "givens": [(W, 400, "kJ"), (Q_in, 1000, "kJ")],
        "result_unit": "percent",
    },
]

render_subject_page("Thermodynamics", EXAMPLES)
