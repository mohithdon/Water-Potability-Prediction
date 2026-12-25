
import streamlit as st
import pandas as pd
import joblib

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AquaPredict",
    page_icon="💧",
    layout="wide"
)

# ==========================================
# CUSTOM CSS - HIGH CONTRAST THEME
# ==========================================

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: linear-gradient(
        135deg,
        #e0f2fe,
        #f0f9ff,
        #dbeafe
    );
    color: #172554;
}

/* MAIN CONTENT TEXT */
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] li,
[data-testid="stMain"] span,
[data-testid="stMain"] small {
    color: #172554;
}

/* HEADINGS */
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: #0c4a6e !important;
    font-weight: 750;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #082f49,
        #075985
    );
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* SIDEBAR RADIO OPTIONS */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: white !important;
}

/* TOP HEADER */
[data-testid="stHeader"] {
    background: transparent;
}

/* MAIN CONTENT */
[data-testid="stMainBlockContainer"] {
    padding-top: 2rem;
}

/* HERO SECTION */
.hero {
    background: linear-gradient(
        120deg,
        #075985,
        #0284c7
    );
    padding: 30px;
    border-radius: 18px;
    text-align: center;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 40px;
}

.hero p {
    color: #ffffff !important;
    font-size: 17px;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #ffffff;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #bae6fd;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
}

[data-testid="stMetric"] label,
[data-testid="stMetric"] label *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricDelta"] {
    color: #0c4a6e !important;
}

/* FORMS */
[data-testid="stForm"] {
    background: #ffffff;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #bae6fd;
    box-shadow: 0 4px 15px rgba(15, 23, 42, 0.06);
}

/* INPUT LABELS */
[data-testid="stMain"] [data-testid="stWidgetLabel"] p {
    color: #0c4a6e !important;
    font-weight: 650;
}

/* INPUT TEXT */
[data-testid="stMain"] input {
    color: #172554 !important;
    background-color: #ffffff !important;
}

/* PREDICTION BUTTON */
[data-testid="stFormSubmitButton"] button {
    background: #0284c7 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    height: 48px;
    font-weight: bold;
}

[data-testid="stFormSubmitButton"] button p {
    color: #ffffff !important;
}

[data-testid="stFormSubmitButton"] button:hover {
    background: #075985 !important;
}

/* ALERTS */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: inherit;
}

/* DATA TABLE */
[data-testid="stDataFrame"] {
    background: #ffffff;
    border-radius: 12px;
}

/* DIVIDERS */
hr {
    border-color: #93c5fd;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD MODEL
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("random_forest.joblib")


try:
    model = load_model()
except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()


# ==========================================
# PROJECT METRICS
# ==========================================

model_results = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest"
    ],
    "Accuracy": [52.4, 63.9, 64.2],
    "F1 Score": [46.6, 33.2, 49.7]
})


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("💧 AquaPredict")
    st.caption("WATER QUALITY INTELLIGENCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Home Dashboard",
            "🔬 Water Prediction",
            "📊 Model Performance",
            "ℹ️ About Project"
        ]
    )

    st.divider()

    st.markdown("### 🤖 Active ML Model")
    st.info("Random Forest Classifier")

    st.caption("Built with Python and Streamlit")


# ==========================================
# HOME DASHBOARD
# ==========================================

if page == "🏠 Home Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>💧 AquaPredict</h1>
        <p>Intelligent Water Quality Analysis Using Machine Learning</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.subheader("Welcome to AquaPredict")

    st.write(
        "AquaPredict analyses nine water-quality parameters "
        "and predicts whether a water sample belongs to the "
        "potable or non-potable class."
    )

    st.divider()

    st.subheader("📈 Project Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Dataset Records", "3,276")
    c2.metric("Input Features", "9")
    c3.metric("ML Algorithms", "3")

    st.write("")

    st.subheader("🏆 Best Performing Model")

    c1, c2 = st.columns(2)

    c1.metric("Random Forest Accuracy", "64.2%")
    c2.metric("Random Forest F1 Score", "49.7%")

    st.info(
        "Random Forest achieved the highest test accuracy "
        "and F1 score among the three evaluated models."
    )


# ==========================================
# WATER PREDICTION
# ==========================================

elif page == "🔬 Water Prediction":

    st.title("🔬 Water Potability Prediction")

    st.write(
        "Enter the nine water-quality parameters "
        "to predict the class of your water sample."
    )

    st.divider()

    with st.form("prediction_form"):

        st.subheader("🧪 Chemical Properties")

        c1, c2, c3 = st.columns(3)

        with c1:
            ph = st.number_input(
                "pH", 0.0, 14.0, 7.2, step=0.1
            )

        with c2:
            hardness = st.number_input(
                "Hardness", min_value=0.0, value=180.0
            )

        with c3:
            solids = st.number_input(
                "Solids", min_value=0.0, value=15000.0
            )

        c4, c5, c6 = st.columns(3)

        with c4:
            chloramines = st.number_input(
                "Chloramines", min_value=0.0, value=7.0
            )

        with c5:
            sulfate = st.number_input(
                "Sulfate", min_value=0.0, value=330.0
            )

        with c6:
            organic_carbon = st.number_input(
                "Organic Carbon", min_value=0.0, value=12.0
            )

        st.subheader("🌊 Physical Properties")

        c7, c8, c9 = st.columns(3)

        with c7:
            conductivity = st.number_input(
                "Conductivity", min_value=0.0, value=400.0
            )

        with c8:
            trihalomethanes = st.number_input(
                "Trihalomethanes", min_value=0.0, value=65.0
            )

        with c9:
            turbidity = st.number_input(
                "Turbidity", min_value=0.0, value=4.0
            )

        submit = st.form_submit_button(
            "🔍 Predict Water Potability"
        )

    if submit:

        sample = pd.DataFrame([{
            "ph": ph,
            "Hardness": hardness,
            "Solids": solids,
            "Chloramines": chloramines,
            "Sulfate": sulfate,
            "Conductivity": conductivity,
            "Organic_carbon": organic_carbon,
            "Trihalomethanes": trihalomethanes,
            "Turbidity": turbidity
        }])

        prediction = model.predict(sample)[0]

        st.divider()
        st.subheader("📋 Prediction Result")

        if prediction == 1:
            st.success(
                "💧 POTABLE — The model predicts "
                "that this sample belongs to the potable class."
            )
        else:
            st.error(
                "⚠️ NOT POTABLE — The model predicts "
                "that this sample belongs to the non-potable class."
            )

        st.subheader("Entered Water Quality Values")

        st.dataframe(
            sample,
            use_container_width=True,
            hide_index=True
        )

        st.info("Prediction Model: Random Forest Classifier")

        st.warning(
            "This is an ML prediction, not a certified drinking-water "
            "safety assessment. Laboratory testing is necessary."
        )


# ==========================================
# MODEL PERFORMANCE
# ==========================================

elif page == "📊 Model Performance":

    st.title("📊 Model Performance Dashboard")

    st.write(
        "Comparison of the three machine-learning algorithms "
        "evaluated in this project."
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    c1.metric("Logistic Regression", "52.4%")
    c2.metric("Decision Tree", "63.9%")
    c3.metric("Random Forest", "64.2%")

    st.subheader("📈 Accuracy Comparison")

    st.bar_chart(
        model_results.set_index("Model")[["Accuracy"]]
    )

    st.subheader("📉 F1 Score Comparison")

    st.bar_chart(
        model_results.set_index("Model")[["F1 Score"]]
    )

    st.subheader("Detailed Results")

    st.dataframe(
        model_results,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "These are the previously reported test-set results "
        "from the project notebook."
    )


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "ℹ️ About Project":

    st.title("ℹ️ About AquaPredict")

    st.write(
        "AquaPredict is a machine-learning application "
        "for classifying water samples based on their "
        "chemical and physical properties."
    )

    st.divider()

    st.subheader("🎯 Project Objective")

    st.write(
        "To develop a predictive system that classifies "
        "water samples into potable and non-potable classes."
    )

    st.subheader("📂 Dataset Information")

    st.write("Dataset: Water Potability Dataset")
    st.write("Records: 3,276")
    st.write("Input features: 9")
    st.write("Target variable: Potability")

    st.subheader("🤖 Algorithms")

    st.write(
        "1. Logistic Regression\n"
        "2. Decision Tree Classifier\n"
        "3. Random Forest Classifier"
    )

    st.subheader("🛠️ Technologies")

    st.write(
        "Python, Pandas, NumPy, Scikit-learn, "
        "Joblib and Streamlit"
    )

    st.subheader("⚙️ Workflow")

    st.write(
        "1. Dataset loading\n"
        "2. Missing-value handling\n"
        "3. Stratified train-test split\n"
        "4. Model training and cross-validation\n"
        "5. Model evaluation\n"
        "6. Water potability prediction"
    )

    st.warning(
        "Machine-learning predictions are not a substitute "
        "for certified laboratory water testing."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#334155; padding:15px;">
        💧 <b>AquaPredict</b><br>
        Water Potability Prediction System<br>
        Developed using Machine Learning and Python
    </div>
    """,
    unsafe_allow_html=True
)
