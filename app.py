from math import ceil
from pathlib import Path

import joblib
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Life expectancy explorer",
    page_icon=":material/public:",
    layout="wide",
)

MODEL_PATH = Path(__file__).resolve().with_name("life-expectancy-model.pkl")

SCENARIO_DEFAULTS = {
    "Balanced baseline": {
        "status": "Developing",
        "gdp": 5000.0,
        "population": 1_000_000,
        "percentage_expenditure": 15.0,
        "total_expenditure": 6.0,
        "income_composition": 0.65,
        "hepatitis_b": 80.0,
        "polio": 80.0,
        "diphtheria": 80.0,
        "hiv_aids": 0.1,
        "measles": 50,
        "adult_mortality": 150.0,
        "infant_deaths": 10,
        "under_five_deaths": 15,
        "thinness_10_19": 4.5,
        "thinness_5_9": 4.5,
        "alcohol": 4.5,
        "bmi": 35.0,
        "schooling": 12.0,
    },
    "Higher health and education indicators": {
        "status": "Developed",
        "gdp": 25_000.0,
        "population": 1_000_000,
        "percentage_expenditure": 60.0,
        "total_expenditure": 10.0,
        "income_composition": 0.85,
        "hepatitis_b": 95.0,
        "polio": 95.0,
        "diphtheria": 95.0,
        "hiv_aids": 0.1,
        "measles": 0,
        "adult_mortality": 80.0,
        "infant_deaths": 5,
        "under_five_deaths": 7,
        "thinness_10_19": 2.0,
        "thinness_5_9": 2.0,
        "alcohol": 4.5,
        "bmi": 25.0,
        "schooling": 16.0,
    },
    "Elevated health challenges": {
        "status": "Developing",
        "gdp": 2000.0,
        "population": 5_000_000,
        "percentage_expenditure": 5.0,
        "total_expenditure": 3.0,
        "income_composition": 0.45,
        "hepatitis_b": 50.0,
        "polio": 55.0,
        "diphtheria": 55.0,
        "hiv_aids": 2.0,
        "measles": 500,
        "adult_mortality": 300.0,
        "infant_deaths": 45,
        "under_five_deaths": 55,
        "thinness_10_19": 12.0,
        "thinness_5_9": 12.0,
        "alcohol": 1.5,
        "bmi": 22.0,
        "schooling": 7.0,
    },
}

for key, value in SCENARIO_DEFAULTS["Balanced baseline"].items():
    st.session_state.setdefault(key, value)


def apply_scenario() -> None:
    for key, value in SCENARIO_DEFAULTS[st.session_state["sample_scenario"]].items():
        st.session_state[key] = value


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


if not MODEL_PATH.is_file():
    st.error("Model file 'life-expectancy-model.pkl' is missing. Keep it beside app.py.")
    st.stop()

model = load_model()

st.title("Life expectancy explorer")
st.caption("Explore how health, education, and economic indicators shape a model-based estimate.")

profile_column, guidance_column = st.columns([1, 2], vertical_alignment="center")
with profile_column:
    st.selectbox(
        "Explore a sample profile",
        options=list(SCENARIO_DEFAULTS),
        key="sample_scenario",
        on_change=apply_scenario,
        help="Choose an illustrative profile, then customize any input.",
    )
with guidance_column:
    st.caption("Sample profiles are illustrative, not real countries.")
    with st.expander("About this estimate", icon=":material/info:"):
        st.write(
            "The model was trained on historical country-level indicators. "
            "This estimate is for exploration, not an official statistic or an "
            "individual health prediction."
        )

input_column = st.container()
with input_column:
    with st.container(border=True):
        st.subheader("Build a country profile")
        st.caption("Adjust values across the categories, then update the estimate.")

        with st.form("profile_form"):
            country_tab, health_tab, mortality_tab, lifestyle_tab = st.tabs(
                ["Country & economy", "Health", "Mortality & demographics", "Education & lifestyle"]
            )

            with country_tab:
                status_str = st.segmented_control(
                    "Development status",
                    options=["Developing", "Developed"],
                    key="status",
                    help="Select the country's development status.",
                    width="stretch",
                )
                col1, col2 = st.columns(2)
                with col1:
                    gdp = st.number_input(
                        "GDP per capita (USD)",
                        min_value=0.0,
                        step=100.0,
                        key="gdp",
                    )
                    population = st.number_input(
                        "Population",
                        min_value=0,
                        step=100_000,
                        key="population",
                    )
                    pct_expenditure = st.slider(
                        "Percentage expenditure",
                        min_value=0.0,
                        max_value=100.0,
                        help="Health expenditure as a percentage of GDP.",
                        key="percentage_expenditure",
                    )
                with col2:
                    total_expenditure = st.slider(
                        "Total health expenditure (%)",
                        min_value=0.0,
                        max_value=100.0,
                        help="Government health expenditure as a percentage of total government expenditure.",
                        key="total_expenditure",
                    )
                    income_comp = st.slider(
                        "Income composition of resources",
                        min_value=0.0,
                        max_value=1.0,
                        step=0.01,
                        key="income_composition",
                    )

            with health_tab:
                st.caption("Immunization coverage and reported health indicators.")
                col1, col2 = st.columns(2)
                with col1:
                    hepatitis_b = st.slider(
                        "Hepatitis B immunization (%)",
                        min_value=0.0,
                        max_value=100.0,
                        key="hepatitis_b",
                    )
                    polio = st.slider(
                        "Polio immunization (%)",
                        min_value=0.0,
                        max_value=100.0,
                        key="polio",
                    )
                    diphtheria = st.slider(
                        "Diphtheria immunization (%)",
                        min_value=0.0,
                        max_value=100.0,
                        key="diphtheria",
                    )
                with col2:
                    hiv_aids = st.slider(
                        "HIV/AIDS deaths (per 1,000)",
                        min_value=0.0,
                        max_value=100.0,
                        step=0.1,
                        key="hiv_aids",
                    )
                    measles = st.number_input(
                        "Measles reported cases",
                        min_value=0,
                        key="measles",
                    )

            with mortality_tab:
                col1, col2 = st.columns(2)
                with col1:
                    adult_mortality = st.slider(
                        "Adult mortality (per 1,000)",
                        min_value=0.0,
                        max_value=1000.0,
                        key="adult_mortality",
                    )
                    infant_deaths = st.number_input(
                        "Infant deaths",
                        min_value=0,
                        key="infant_deaths",
                    )
                    under_five_deaths = st.number_input(
                        "Under-five deaths",
                        min_value=0,
                        key="under_five_deaths",
                    )
                with col2:
                    thinness_10_19 = st.slider(
                        "Thinness, ages 10–19 (%)",
                        min_value=0.0,
                        max_value=100.0,
                        key="thinness_10_19",
                    )
                    thinness_5_9 = st.slider(
                        "Thinness, ages 5–9 (%)",
                        min_value=0.0,
                        max_value=100.0,
                        key="thinness_5_9",
                    )

            with lifestyle_tab:
                col1, col2 = st.columns(2)
                with col1:
                    schooling = st.slider(
                        "Schooling (years)",
                        min_value=0.0,
                        max_value=25.0,
                        step=0.5,
                        key="schooling",
                    )
                    alcohol = st.slider(
                        "Alcohol consumption (litres per capita)",
                        min_value=0.0,
                        max_value=30.0,
                        key="alcohol",
                    )
                with col2:
                    bmi = st.slider(
                        "Average BMI",
                        min_value=0.0,
                        max_value=100.0,
                        key="bmi",
                    )

            st.form_submit_button(
                "Update estimate",
                type="primary",
                icon=":material/refresh:",
                width="stretch",
            )

input_values = {
    "Status": 0 if status_str == "Developing" else 1,
    "Adult Mortality": adult_mortality,
    "infant deaths": infant_deaths,
    "Alcohol": alcohol,
    "percentage expenditure": pct_expenditure,
    "Hepatitis B": hepatitis_b,
    "Measles ": measles,
    " BMI ": bmi,
    "under-five deaths ": under_five_deaths,
    "Polio": polio,
    "Total expenditure": total_expenditure,
    "Diphtheria ": diphtheria,
    " HIV/AIDS": hiv_aids,
    "GDP": gdp,
    "Population": population,
    " thinness  1-19 years": thinness_10_19,
    " thinness 5-9 years": thinness_5_9,
    "Income composition of resources": income_comp,
    "Schooling": schooling,
}
input_df = pd.DataFrame([input_values], columns=model.feature_names_in_)
prediction = float(model.predict(input_df)[0])

with st.container(border=True):
    st.subheader("Your estimate")
    metric_column, gauge_column = st.columns([1, 1.5], vertical_alignment="center")
    with metric_column:
        st.metric(
            "Predicted life expectancy",
            f"{prediction:.1f} years",
            border=True,
            help="A model estimate from the selected country-level inputs.",
        )
        st.caption(f"Profile: {st.session_state.get('sample_scenario', 'Balanced baseline')}")
    with gauge_column:
        gauge_max = max(100, ceil(prediction / 10) * 10)
        gauge = go.Figure(
            go.Indicator(
                mode="gauge",
                value=prediction,
                gauge={
                    "axis": {"range": [0, gauge_max], "nticks": 5},
                    "bar": {"color": "#0f766e"},
                    "bgcolor": "rgba(0, 0, 0, 0)",
                    "borderwidth": 0,
                },
            )
        )
        gauge.update_layout(
            height=190,
            margin=dict(l=18, r=18, t=18, b=8),
            paper_bgcolor="rgba(0, 0, 0, 0)",
        )
        st.plotly_chart(gauge, width="stretch", config={"displayModeBar": False})
    st.caption("The dial is a visual aid; use the estimate above as the model output.")

with st.expander("Review and download this profile", icon=":material/table_view:"):
    profile_summary = pd.DataFrame(
        [
            ("Country & economy", "Development status", status_str),
            ("Country & economy", "GDP per capita (USD)", gdp),
            ("Country & economy", "Population", population),
            ("Country & economy", "Percentage expenditure", pct_expenditure),
            ("Country & economy", "Total health expenditure (%)", total_expenditure),
            ("Country & economy", "Income composition of resources", income_comp),
            ("Health", "Hepatitis B immunization (%)", hepatitis_b),
            ("Health", "Polio immunization (%)", polio),
            ("Health", "Diphtheria immunization (%)", diphtheria),
            ("Health", "HIV/AIDS deaths (per 1,000)", hiv_aids),
            ("Health", "Measles reported cases", measles),
            ("Mortality & demographics", "Adult mortality (per 1,000)", adult_mortality),
            ("Mortality & demographics", "Infant deaths", infant_deaths),
            ("Mortality & demographics", "Under-five deaths", under_five_deaths),
            ("Mortality & demographics", "Thinness, ages 10–19 (%)", thinness_10_19),
            ("Mortality & demographics", "Thinness, ages 5–9 (%)", thinness_5_9),
            ("Education & lifestyle", "Schooling (years)", schooling),
            ("Education & lifestyle", "Alcohol consumption (litres per capita)", alcohol),
            ("Education & lifestyle", "Average BMI", bmi),
            ("Prediction", "Predicted life expectancy (years)", round(prediction, 2)),
        ],
        columns=["Category", "Indicator", "Value"],
    )
    profile_summary["Value"] = profile_summary["Value"].map(str)
    st.dataframe(profile_summary, hide_index=True, width="stretch")
    st.download_button(
        "Download profile as CSV",
        data=profile_summary.to_csv(index=False).encode("utf-8"),
        file_name="life_expectancy_profile.csv",
        mime="text/csv",
        icon=":material/download:",
    )
