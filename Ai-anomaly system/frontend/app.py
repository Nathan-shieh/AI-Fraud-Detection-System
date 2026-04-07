import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="AI Monitoring System", layout="wide")

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.title("⚙️ Controls")

domain = st.sidebar.selectbox(
    "Select Domain",
    ["Banking", "Cybersecurity", "E-commerce"]
)

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Dashboard", "Analytics", "Reports"]
)

# -------------------------------
# DATA GENERATION
# -------------------------------
def generate_data(domain):
    np.random.seed()

    data = []

    for i in range(100):

        # ---------------- BANKING ----------------
        if domain == "Banking":
            value = np.random.randint(1000, 50000)
            col_name = "Amount (₹)"
            location = np.random.choice(["Chennai", "Mumbai", "Delhi"])
            typ = np.random.choice(["UPI", "Card", "Net Banking"])

            # Risk Logic (mixed)
            if value > 30000:
                risk = "High"
            elif value > 15000:
                risk = "Medium"
            else:
                risk = "Low"

        # ---------------- CYBERSECURITY ----------------
        elif domain == "Cybersecurity":
            value = np.random.randint(50, 1500)  # Packet size
            col_name = "Packet Size (KB)"
            location = np.random.choice(["Server-1", "Cloud-A", "Cloud-B"])
            typ = np.random.choice(["Login Attempt", "File Access", "Malware Alert"])

            # Smart Risk Logic
            if typ == "Malware Alert" or value > 1000:
                risk = "High"
            elif value > 500:
                risk = "Medium"
            else:
                risk = "Low"

        # ---------------- E-COMMERCE ----------------
        else:
            value = np.random.randint(500, 50000)
            col_name = "Order Value (₹)"
            location = np.random.choice(["Warehouse", "Customer City", "Delivery Hub"])
            typ = np.random.choice(["Order", "Return", "Payment"])

            # Risk Logic
            if value > 25000:
                risk = "High"
            elif value > 12000:
                risk = "Medium"
            else:
                risk = "Low"

        data.append([i, value, location, typ, risk])

    df = pd.DataFrame(data, columns=["Transaction ID", col_name, "Location", "Type", "Risk"])

    return df, col_name

df, value_column = generate_data(domain)

# -------------------------------
# HOME
# -------------------------------
if page == "Home":
    st.title("🚀 AI Monitoring System")

    st.success("✅ System Running Smoothly")

    st.subheader("🔍 About")
    st.write(f"This system monitors anomalies in **{domain} domain** using AI.")

    st.subheader("💡 Features")
    st.markdown("""
    - Real-time monitoring  
    - AI-based risk detection  
    - Domain-specific analysis  
    - Interactive dashboard  
    """)

# -------------------------------
# DASHBOARD
# -------------------------------
elif page == "Dashboard":
    st.title("📊 Monitoring Dashboard")

    total = len(df)
    high = len(df[df["Risk"] == "High"])
    rate = round((high / total) * 100, 2)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Records", total)
    col2.metric("High Risk", high)
    col3.metric("Risk Rate (%)", rate)

    st.subheader("📄 Live Data")

    # Highlight ONLY High cell
    def highlight_risk(val):
        if val == "High":
            return "background-color: red; color: white"
        return ""

    styled_df = df.style.map(highlight_risk, subset=["Risk"])

    st.dataframe(styled_df, use_container_width=True)

    # Investigation Panel
    st.subheader("🔍 Investigation Panel")

    selected = st.selectbox("Select Transaction ID", df["Transaction ID"])
    row = df[df["Transaction ID"] == selected].iloc[0]

    st.json(row.to_dict())

# -------------------------------
# ANALYTICS
# -------------------------------
elif page == "Analytics":
    st.title("📈 Analytics")

    st.subheader("Risk Distribution")
    st.bar_chart(df["Risk"].value_counts())

    st.subheader("Trend Analysis")
    st.line_chart(df[value_column])

# -------------------------------
# REPORTS
# -------------------------------
elif page == "Reports":
    st.title("📑 Reports")

    st.dataframe(df)

    st.download_button(
        "Download Report",
        df.to_csv(index=False),
        "report.csv"
    )

# -------------------------------
