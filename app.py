import streamlit as st
import pandas as pd
import sys

# Add python folder to path
sys.path.append("python")

from predictor import predict_credit_risk

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Credit Risk Prediction System",
    page_icon="💳",
    layout="wide"
)

st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#1f77b4;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("💳 Credit Risk Prediction")

st.sidebar.markdown("---")

st.sidebar.write("### Technology Stack")

st.sidebar.success("""
✔ Python

✔ SQLite

✔ SQL

✔ Pandas

✔ Scikit-Learn

✔ Streamlit

✔ Machine Learning
""")

st.sidebar.markdown("---")

st.sidebar.info(
    "This application predicts the probability "
    "of loan default using a trained Machine Learning model."
)

# --------------------------------------------------
# Title
# --------------------------------------------------

st.markdown(
    "<div class='main-title'>💳 Credit Risk Prediction System</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Machine Learning based Loan Default Prediction Dashboard</div>",
    unsafe_allow_html=True
)

st.markdown("---")

# --------------------------------------------------
# Tabs
# --------------------------------------------------

tab1, tab2 = st.tabs([
    "🔍 Predict Credit Risk",
    "📊 Portfolio Analytics"
])

# ==================================================
# TAB 1
# ==================================================

with tab1:

    st.header("Customer Details")

    col1, col2 = st.columns(2)

    with col1:

        age = st.slider("Age", 21, 70, 35)

        occupation = st.selectbox(
            "Occupation",
            ["Salaried", "Self-Employed", "Business"]
        )

        annual_income = st.number_input(
            "Annual Income (₹)",
            min_value=100000,
            max_value=5000000,
            value=1200000,
            step=50000
        )

        credit_score = st.slider(
            "Credit Score",
            300,
            900,
            700
        )

        existing_loan = st.selectbox(
            "Existing Loan",
            ["No", "Yes"]
        )

        dependents = st.slider(
            "Dependents",
            0,
            6,
            1
        )

    with col2:

        loan_amount = st.number_input(
            "Loan Amount (₹)",
            min_value=50000,
            max_value=5000000,
            value=800000,
            step=50000
        )

        loan_term = st.selectbox(
            "Loan Term (Months)",
            [12, 24, 36, 48, 60, 84, 120, 180, 240]
        )

        interest_rate = st.slider(
            "Interest Rate (%)",
            5.0,
            20.0,
            9.5
        )

        missed_payments = st.slider(
            "Missed Payments",
            0,
            10,
            1
        )

        previous_default = st.selectbox(
            "Previous Default",
            ["No", "Yes"]
        )

        dti_ratio = st.slider(
            "Debt-to-Income Ratio",
            5,
            80,
            30
        )

    if st.button(
        "🚀 Predict Credit Risk",
        use_container_width=True,
        type="primary"
    ):

        customer = {

            "Age": age,
            "Occupation": occupation,
            "Annual_Income": annual_income,
            "Credit_Score": credit_score,
            "Existing_Loan": existing_loan,
            "Dependents": dependents,
            "Loan_Amount": loan_amount,
            "Loan_Term": loan_term,
            "Interest_Rate": interest_rate,
            "Missed_Payments": missed_payments,
            "Previous_Default": previous_default,
            "DTI_Ratio": dti_ratio

        }

        result = predict_credit_risk(customer)

        probability = result["probability"]

        st.divider()

        st.subheader("Prediction Result")

        m1, m2 = st.columns(2)

        with m1:
            st.metric(
                "Probability of Default",
                f"{probability:.2f}%"
            )

        with m2:
            st.metric(
                "Risk Category",
                result["risk"]
            )

        st.progress(probability / 100)

        if result["risk"] == "LOW":
            st.success("✅ Loan can be approved.")

        elif result["risk"] == "MEDIUM":
            st.warning("⚠ Further financial verification recommended.")

        else:
            st.error("❌ Manual credit review required.")

        st.info(result["recommendation"])

        st.subheader("Customer Summary")

        summary = pd.DataFrame({
            "Field": customer.keys(),
            "Value": customer.values()
        })

        st.table(summary)

# ==================================================
# TAB 2
# ==================================================

with tab2:

    st.header("Portfolio Analytics")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Portfolio Insights")

        st.image(
            "assets/loan_status_distribution.png",
            caption="Loan Status Distribution",
            use_container_width=True
        )

        st.image(
            "assets/occupation_defaults.png",
            caption="Occupation-wise Defaults",
            use_container_width=True
        )

        st.image(
            "assets/credit_score_segments.png",
            caption="Credit Score Segments",
            use_container_width=True
        )

    with col2:
        st.subheader("📊 Model Performance")

        st.image(
            "assets/confusion_matrix.png",
            caption="Confusion Matrix",
            use_container_width=True
        )

        st.image(
            "assets/feature_importance.png",
            caption="Feature Importance",
            use_container_width=True
        )

        st.markdown("---")

        st.caption(
            "Built using Python • SQLite • SQL • Scikit-Learn • Streamlit"
        )