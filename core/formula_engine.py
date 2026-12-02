import sympy as sp


def derive_expression(equation: sp.Equality, unknown: sp.Symbol) -> sp.Expr:
    """Rearrange an equation to express the requested unknown."""
    solutions = sp.solve(equation, unknown)
    if not solutions:
        raise ValueError(f"Could not solve the equation for {unknown}.")
    return solutions[0]


def evaluate_expression(expression: sp.Expr, values: dict[sp.Symbol, float]) -> sp.Expr:
    """Substitute given numeric values and evaluate the expression."""
    missing = expression.free_symbols.difference(values)
    if missing:
        names = ", ".join(sorted(str(symbol) for symbol in missing))
        raise ValueError(f"Missing values for: {names}.")
    return expression.subs(values).evalf()


def format_formula(equation: sp.Equality) -> str:
    return sp.latex(equation)
