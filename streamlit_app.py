import streamlit as st

from core.unit_convert import render_unit_converter


st.set_page_config(
    page_title="MechStudy",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("MechStudy")
st.caption("Worked examples and problem-solving practice for mechanical engineering.")
render_unit_converter()

pages = [
    st.Page("pages/engineering_mechanics.py", title="Engineering Mechanics", icon="⚖️"),
    st.Page("pages/strength_of_materials.py", title="Strength of Materials", icon="🔩"),
    st.Page("pages/thermodynamics.py", title="Thermodynamics", icon="🌡️"),
    st.Page("pages/fluid_mechanics.py", title="Fluid Mechanics", icon="💧"),
]

navigation = st.navigation(pages)
navigation.run()
