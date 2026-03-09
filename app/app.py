import streamlit as st
import pandas as pd

# Page title
st.title("🛒 Retail Product Recommendation System")

st.write(
"This application recommends grocery products based on purchase patterns "
"discovered using Market Basket Analysis (Apriori Algorithm)."
)

# Load recommendation rules
rules = pd.read_csv("data/recommendation_rules.csv")

# Clean product names (remove brackets from Apriori output)
rules['antecedents'] = rules['antecedents'].str.replace(r"[()']", "", regex=True)
rules['consequents'] = rules['consequents'].str.replace(r"[()']", "", regex=True)

# Create product list for dropdown
products = sorted(set(rules['antecedents']) | set(rules['consequents']))

# Product selector
product = st.selectbox("Select a product", products)

# Button to trigger recommendation
if st.button("Get Recommendations"):

    rec1 = rules[rules['antecedents'] == product]
    rec2 = rules[rules['consequents'] == product]

    st.subheader("Recommended Products")

    if not rec1.empty:
        for _, row in rec1.iterrows():
            st.write(f"🛒 {row['consequents']}  | Confidence: {round(row['confidence'],2)}")

    if not rec2.empty:
        for _, row in rec2.iterrows():
            st.write(f"🛒 {row['antecedents']}  | Confidence: {round(row['confidence'],2)}")

    if rec1.empty and rec2.empty:
        st.write("No recommendations found for this product.")