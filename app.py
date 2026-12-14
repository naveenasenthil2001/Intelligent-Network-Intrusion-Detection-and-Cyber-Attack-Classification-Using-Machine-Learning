import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Network Intrusion Detection",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------
# 2. Load Model and Encoder
# --------------------------------

@st.cache_resource
def load_models():
    model = joblib.load("best_xgboost_intrusion_model.pkl")
    encoder = joblib.load("attack_label_encoder.pkl")
    return model, encoder

model, label_encoder = load_models()

# --------------------------------
# 3. Project Title and Description
# --------------------------------

st.title("🛡️ Intelligent Network Intrusion Detection System")

st.write(
    "This application uses a trained XGBoost machine learning model "
    "to classify network traffic into normal traffic and different "
    "cyberattack categories."
)

st.divider()

# --------------------------------
# 4. CSV Upload
# --------------------------------

st.subheader("Upload Network Traffic Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.success("Dataset uploaded successfully!")

    # --------------------------------
    # 5. Dataset Preview
    # --------------------------------

    st.subheader("Dataset Preview")

    st.dataframe(data.head(10), use_container_width=True)

    col1, col2 = st.columns(2)

    col1.metric("Total Records", data.shape[0])
    col2.metric("Total Columns", data.shape[1])

    # --------------------------------
    # 6. Validate Dataset Features
    # --------------------------------

    expected_features = list(model.feature_names_in_)

    missing_features = [
        col for col in expected_features
        if col not in data.columns
    ]

    extra_features = [
        col for col in data.columns
        if col not in expected_features
    ]

    if missing_features:

        st.error(
            "Required features are missing: "
            + ", ".join(missing_features)
        )

    elif extra_features:

        st.warning(
            "Extra columns will be ignored: "
            + ", ".join(extra_features)
        )

    # --------------------------------
    # 7. Predict Attack Categories
    # --------------------------------

    else:

        if st.button("Predict Attack Categories"):

            input_data = data[expected_features]

            predictions = model.predict(input_data)

            predicted_labels = label_encoder.inverse_transform(
                predictions.astype(int)
            )

            results = data.copy()

            results["Predicted Attack Type"] = predicted_labels

            st.success("Predictions completed successfully!")

            # --------------------------------
            # 8. Prediction Results
            # --------------------------------

            st.subheader("Prediction Results")

            st.dataframe(
                results,
                use_container_width=True
            )

            # --------------------------------
            # 9. Attack Distribution
            # --------------------------------

            st.subheader("Attack Category Distribution")

            attack_counts = results[
                "Predicted Attack Type"
            ].value_counts()

            st.bar_chart(attack_counts)

            # --------------------------------
            # 10. Download Results
            # --------------------------------

            csv = results.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Prediction Results",
                data=csv,
                file_name="intrusion_detection_results.csv",
                mime="text/csv"
            )
