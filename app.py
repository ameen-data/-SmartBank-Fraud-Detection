
import streamlit as st
import pandas as pd
import joblib

# ----------------------------------
# 1. Load Machine Learning Model
# ----------------------------------

model = joblib.load("smartbank_fraud_model.pkl")

# ----------------------------------
# 2. Streamlit Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="SmartBank Fraud Detection",
    page_icon="🏦",
    layout="wide"
)

# ----------------------------------
# 3. Application Title
# ----------------------------------

st.title("🏦 SmartBank")
st.subheader("Intelligent Banking Fraud Detection System")

st.write(
    "This application uses Machine Learning "
    "to identify potentially fraudulent banking transactions."
)

st.divider()

# ----------------------------------
# 4. Transaction Input Form
# ----------------------------------

st.header("Enter Transaction Details")

with st.form("fraud_detection_form"):

    col1, col2 = st.columns(2)

    with col1:

        transaction_amount = st.number_input(
            "Transaction Amount (₹)",
            min_value=0.0,
            value=5000.0
        )

        transaction_type = st.selectbox(
            "Transaction Type",
            ["UPI", "ATM", "Online", "Transfer", "POS"]
        )

        account_age_days = st.number_input(
            "Account Age (Days)",
            min_value=0,
            value=365
        )

    with col2:

        transactions_last_24h = st.number_input(
            "Transactions in Last 24 Hours",
            min_value=0,
            value=3
        )

        avg_transaction_amount = st.number_input(
            "Average Transaction Amount (₹)",
            min_value=0.0,
            value=3000.0
        )

        international_transaction = st.selectbox(
            "International Transaction",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

    submit = st.form_submit_button(
        "🔍 Detect Fraud",
        use_container_width=True
    )

# ----------------------------------
# 5. Fraud Prediction
# ----------------------------------

if submit:

    # Feature Engineering

    amount_ratio = (
        transaction_amount /
        (avg_transaction_amount + 1)
    )

    high_amount = int(
        transaction_amount > 10000
    )

    frequent_transaction = int(
        transactions_last_24h > 10
    )

    # Account Category

    if account_age_days <= 30:
        account_category = "New Account"

    elif account_age_days <= 365:
        account_category = "Young Account"

    else:
        account_category = "Established Account"

    # Create Input DataFrame

    input_data = pd.DataFrame([{
        "Transaction_Amount": transaction_amount,
        "Transaction_Type": transaction_type,
        "Account_Age_Days": account_age_days,
        "Transactions_Last_24H": transactions_last_24h,
        "Avg_Transaction_Amount": avg_transaction_amount,
        "International_Transaction": international_transaction,
        "Amount_Ratio": amount_ratio,
        "High_Amount": high_amount,
        "Frequent_Transaction": frequent_transaction,
        "Account_Category": account_category
    }])

    # Prediction

    prediction = model.predict(input_data)[0]

    # Fraud Probability

    probability = model.predict_proba(input_data)[0][1]

    fraud_percentage = probability * 100

    st.divider()

    st.header("Prediction Results")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Fraud Probability",
            f"{fraud_percentage:.2f}%"
        )

    with col2:

        if prediction == 1:

            st.error("🚨 Potential Fraud Detected")

        else:

            st.success("✅ Legitimate Transaction")

    with col3:

        if fraud_percentage >= 70:
            risk_level = "High Risk"

        elif fraud_percentage >= 40:
            risk_level = "Medium Risk"

        else:
            risk_level = "Low Risk"

        st.metric(
            "Transaction Risk",
            risk_level
        )

    # Progress Bar

    st.progress(
        min(max(int(fraud_percentage), 0), 100)
    )

    # Transaction Summary

    st.subheader("Transaction Summary")

    st.dataframe(
        input_data,
        use_container_width=True
    )

    st.warning(
        "Educational demonstration only. "
        "This model uses synthetic data and must not "
        "be used for real banking decisions."
    )
