import streamlit as st
from pint import UnitRegistry
from pint.errors import DimensionalityError, UndefinedUnitError


ureg = UnitRegistry()


def convert_value(value: float, from_unit: str, to_unit: str) -> float:
    quantity = value * ureg(from_unit)
    return float(quantity.to(to_unit).magnitude)


def format_quantity(value: float, unit: str) -> str:
    if unit == "percent":
        quantity = ureg.Quantity(value * 100, "percent")
    else:
        quantity = ureg.Quantity(value, unit)
    if unit == "dimensionless":
        return f"{quantity.magnitude:.6g} (dimensionless)"
    return f"{quantity.magnitude:.6g} {quantity.units:~P}"


def render_unit_converter() -> None:
    with st.sidebar:
        st.header("Unit converter")
        with st.form("unit_converter_form"):
            value = st.number_input("Value", value=1.0, format="%.6g")
            from_unit = st.text_input("From unit", value="meter")
            to_unit = st.text_input("To unit", value="foot")
            submitted = st.form_submit_button("Convert")

        if submitted:
            try:
                converted = convert_value(value, from_unit.strip(), to_unit.strip())
                st.success(f"{value:g} {from_unit} = {converted:.6g} {to_unit}")
            except (DimensionalityError, UndefinedUnitError, ValueError) as error:
                st.error(f"Could not convert these units: {error}")
