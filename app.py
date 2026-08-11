import streamlit as st
import pandas as pd
# pyright: ignore[reportMissingImports]
import joblib
import plotly.graph_objects as go

# ---------------------------------------------------------
# 1. Page Configuration & Custom Style
# ---------------------------------------------------------
st.set_page_config(
    page_title="Life Expectancy Predictor",
    page_icon="🌍",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    h1, h2, h3 {
        color: #2c3e50;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
        padding: 10px 24px;
        font-size: 18px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: scale(1.05);
    }
    </style>
""", unsafe_allow_html=True)


st.title("🌍 Interactive Life Expectancy Predictor")
st.write("Explore how different health and economic metrics impact life expectancy using our trained model.")

# ---------------------------------------------------------
# 2. Load Trained Model
# ---------------------------------------------------------
@st.cache_resource
def load_model():
    # Update filename to match the actual file in the directory
    return joblib.load('life-expectancy-model.pkl')

try:
    model = load_model()
except Exception as e:
    st.error(f"Failed to load model file. Make sure 'life-expectancy-model.pkl' is in the project folder.\nDetails: {e}")
    st.stop()

# ---------------------------------------------------------
# 3. Interactive User Input Form (Sidebar & Main Area)
# ---------------------------------------------------------
st.sidebar.header("🔧 Adjust Metrics")
st.sidebar.write("Tweak the parameters below and see how the prediction changes in real-time.")

# Grouping inputs for better interactivity
with st.sidebar.expander("🌍 Country Status & Economy", expanded=True):
    status_str = st.radio("Development Status", options=["Developing", "Developed"], horizontal=True)
    status_val = 0 if status_str == "Developing" else 1
    gdp = st.number_input("GDP per capita (USD)", min_value=0.0, value=5000.0, step=100.0)
    population = st.number_input("Population", min_value=0, value=1000000, step=100000)
    pct_expenditure = st.slider("Percentage Expenditure (% of GDP)", 0.0, 100.0, 15.0)
    total_expenditure = st.slider("Total Expenditure (% Govt Spend)", 0.0, 100.0, 6.0)
    income_comp = st.slider("Income Composition of Resources (0-1)", 0.0, 1.0, 0.65, 0.01)

with st.sidebar.expander("🏥 Health & Immunization", expanded=False):
    hepatitis_b = st.slider("Hepatitis B Immunization (%)", 0.0, 100.0, 80.0)
    polio = st.slider("Polio Immunization (%)", 0.0, 100.0, 80.0)
    diphtheria = st.slider("Diphtheria Immunization (%)", 0.0, 100.0, 80.0)
    hiv_aids = st.slider("HIV/AIDS Deaths (per 1000)", 0.0, 100.0, 0.1, 0.1)
    measles = st.number_input("Measles Reported Cases", min_value=0, value=50)

with st.sidebar.expander("📉 Mortality & Demographics", expanded=False):
    adult_mortality = st.slider("Adult Mortality (per 1000)", 0.0, 1000.0, 150.0)
    infant_deaths = st.number_input("Infant Deaths (per 1000)", min_value=0, value=10)
    under_five_deaths = st.number_input("Under-Five Deaths (per 1000)", min_value=0, value=15)
    thinness_10_19 = st.slider("Thinness 10–19 Years (%)", 0.0, 100.0, 4.5)
    thinness_5_9 = st.slider("Thinness 5–9 Years (%)", 0.0, 100.0, 4.5)

with st.sidebar.expander("🍏 Lifestyle & Education", expanded=False):
    alcohol = st.slider("Alcohol Consumption (litres/capita)", 0.0, 30.0, 4.5)
    bmi = st.slider("Average BMI", 0.0, 100.0, 35.0)
    schooling = st.slider("Schooling (Years)", 0.0, 25.0, 12.0, 0.5)

# ---------------------------------------------------------
# 4. Construct DataFrame Matching Exact Feature Names
# ---------------------------------------------------------
input_dict = {
    'Status': status_val,
    'Adult Mortality': adult_mortality,
    'infant deaths': infant_deaths,
    'Alcohol': alcohol,
    'percentage expenditure': pct_expenditure,
    'Hepatitis B': hepatitis_b,
    'Measles ': measles,
    ' BMI ': bmi,
    'under-five deaths ': under_five_deaths,
    'Polio': polio,
    'Total expenditure': total_expenditure,
    'Diphtheria ': diphtheria,
    ' HIV/AIDS': hiv_aids,
    'GDP': gdp,
    'Population': population,
    ' thinness  1-19 years': thinness_10_19,
    ' thinness 5-9 years': thinness_5_9,
    'Income composition of resources': income_comp,
    'Schooling': schooling
}

input_df = pd.DataFrame([input_dict])

# ---------------------------------------------------------
# 5. Prediction Execution & Interactive Visualization
# ---------------------------------------------------------
col1, col2 = st.columns([1, 1.5])

with col1:
    st.subheader("Your Input Summary")
    st.dataframe(input_df.T.rename(columns={0: "Value"}), use_container_width=True)

with col2:
    st.subheader("Prediction Dashboard")
    
    # Calculate prediction automatically (reactive layout)
    prediction = model.predict(input_df)[0]
    
    # Create an interactive Plotly Gauge Chart for the result
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = prediction,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Predicted Life Expectancy (Years)", 'font': {'size': 24, 'color': '#2c3e50'}},
        gauge = {
            'axis': {'range': [30, 95], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "#4CAF50"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [30, 55], 'color': '#ff9999'},
                {'range': [55, 75], 'color': '#ffff99'},
                {'range': [75, 95], 'color': '#99ff99'}],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': prediction}
        }
    ))
    
    fig.update_layout(height=400, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)
    
    st.success(f"🌟 **Expected Life Expectancy: {prediction:.2f} years**")