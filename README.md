# 🌍 Life Expectancy Predictor

![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.61%2B-FF4B4B.svg)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.6%2B-F7931E.svg)
![Docker](https://img.shields.io/badge/Docker-Supported-2496ED.svg)

An interactive machine learning web application built with **Streamlit**, **Pandas**, **Plotly**, and **scikit-learn** that predicts the life expectancy of a country's population based on various health, demographic, and socioeconomic indicators.

---

## 🚀 Features

- **Guided profile builder**: Explore 19 indicators in four categories, with illustrative starting profiles to make comparisons quick.
- **On-demand predictions**: Adjust inputs together and update the estimate when ready using the trained Random Forest Regressor.
- **Clear result dashboard**: Review the estimate and a simple Plotly gauge without implying unsupported risk categories.
- **Exportable input summary**: Review the complete profile and download its inputs and prediction as a CSV.
- **Robust Model Accuracy**: High-accuracy model ($R^2 \approx 0.9669$, $MAE \approx 1.11$ years) trained on historical World Health Organization (WHO) datasets.
- **Docker Ready**: Fully containerized application for easy deployment across environments.

---

## 📂 Project Structure

- `app.py`: The main Streamlit web application. Contains the guided input form, model invocation, and Plotly visualization.
- `train_with_RF (1).ipynb`: Jupyter notebook containing data preprocessing, exploratory analysis, and training of the Random Forest model.
- `Doing_XGboost.ipynb`: Jupyter notebook detailing model comparison and experiments using the XGBoost algorithm.
- `life-expectancy-model.pkl`: Serialized pre-trained Random Forest model loaded by the Streamlit application.
- `Life Expectancy Data.csv`: Raw dataset containing global country health statistics (sourced from WHO/Kaggle).
- `life_expectancy_clean.csv`: Preprocessed dataset used for model training and testing.
- `requirements.txt`: Python package requirements.
- `DockerFile`: Docker configuration to run the Streamlit app in an isolated container.

---

## 📊 Dataset & Metrics

The predictive model uses 19 input parameters from the WHO dataset, categorized into:

### 1. Country & Economy
- **Status**: Development status of the country (Developed or Developing).
- **GDP**: Gross Domestic Product per capita (in USD).
- **Population**: Total country population.
- **Percentage Expenditure**: Expenditure on health as a percentage of GDP per capita (%).
- **Total Expenditure**: General government expenditure on health as a percentage of total government expenditure (%).
- **Income Composition of Resources**: Human Development Index in terms of income composition of resources (index ranging from 0 to 1).

### 2. Health & Immunization
- **Hepatitis B**: Hepatitis B immunization coverage among 1-year-olds (%).
- **Polio**: Polio immunization coverage among 1-year-olds (%).
- **Diphtheria**: Diphtheria, tetanus toxoid, and pertussis (DTP3) immunization coverage among 1-year-olds (%).
- **Measles**: Number of reported cases per 1000 population.
- **HIV/AIDS**: Deaths per 1000 live births (0-4 years) due to HIV/AIDS.

### 3. Demographics & Mortality
- **Adult Mortality**: Probability of dying between 15 and 60 years per 1000 population.
- **Infant Deaths**: Number of infant deaths per 1000 population.
- **Under-Five Deaths**: Number of under-five deaths per 1000 population.
- **Thinness (10-19 Years)**: Prevalence of thinness among children and adolescents aged 10 to 19 (%).
- **Thinness (5-9 Years)**: Prevalence of thinness among children aged 5 to 9 (%).

### 4. Lifestyle & Education
- **Alcohol**: Recorded alcohol consumption per capita (liters of pure alcohol).
- **BMI**: Average Body Mass Index of the entire population.
- **Schooling**: Number of years of schooling (years).

---

## 📈 Model Performance

The final model deployed in `app.py` is a **Random Forest Regressor** trained on 80% of the dataset:

| Metric | Value |
| :--- | :--- |
| **Train/Test Split** | 80% Train (2,350 samples) / 20% Test (588 samples) |
| **Mean Absolute Error (MAE)** | **1.11 years** |
| **Coefficient of Determination ($R^2$ Score)** | **0.9669** |

*Note: Feature importance analysis indicates that **Schooling**, **Income composition of resources**, **HIV/AIDS**, and **Adult Mortality** are the top predictors influencing life expectancy.*

---

## 🛠️ Installation & Setup

You can run this application either locally using Python or via Docker.

### Option 1: Running Locally (Python)

#### 1. Clone/Navigate to the Repository
```bash
cd life_expectancy_app
```

#### 2. Set Up a Virtual Environment (Recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Run the Streamlit App
```bash
streamlit run app.py
```
This will start the local server and open the application in your default web browser (typically at `http://localhost:8501`).

### Option 2: Running with Docker 🐳

If you have Docker installed, you can easily build and run the app without setting up a local Python environment.

#### 1. Build the Docker Image
```bash
docker build -t life-expectancy-app -f DockerFile .
```

#### 2. Run the Docker Container
```bash
docker run -p 8501:8501 life-expectancy-app
```
Access the application by navigating to `http://localhost:8501` in your browser.

### Option 3: Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository. Keep `app.py`, `requirements.txt`, and `life-expectancy-model.pkl` in the repository; the model file must be beside `app.py`.
2. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) and select **Create app**.
3. Choose the GitHub repository and branch, then set **Main file path** to `app.py`.
4. In **Advanced settings**, choose Python 3.12, then deploy.

App dependencies are pinned in `requirements.txt` for repeatable installs. Keep the Community Cloud Python version set to 3.12 so pandas and scikit-learn install from prebuilt wheels instead of taking the slow source-build path. The Docker image uses the same Python version and excludes notebooks, datasets, and local environments from its build context. For details, see the [Community Cloud deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy).

---

## 💡 How to Use

1. **Choose a starting profile**: Optionally select an illustrative sample from the sidebar.
2. **Adjust indicators**: Use the tabs to edit country, health, mortality, and lifestyle inputs.
3. **Update the estimate**: Submit the form to calculate the life expectancy estimate.
4. **Review or export**: Open the profile summary to inspect the inputs and download them as a CSV.

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request if you'd like to improve the model, add new features, or fix bugs.

## 📝 License

This project is open-source and available under the MIT License.
