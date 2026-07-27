import streamlit as st
import os
import plotly.express as px
from dotenv import load_dotenv

from monday_api import fetch_board
from query_engine import ask_ai
from data_cleaner import clean_dataframe
from leadership import leadership_summary

load_dotenv()

st.set_page_config(
    page_title="Monday.com Business Intelligence Agent",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Monday.com Business Intelligence Agent")
st.caption("Founder-level AI Business Intelligence powered by Monday.com")

# ==============================
# Load Monday.com Data
# ==============================

try:
    deals = clean_dataframe(fetch_board(os.getenv("DEALS_BOARD_ID")))
    workorders = clean_dataframe(fetch_board(os.getenv("WORK_BOARD_ID")))
except Exception as e:
    st.error("❌ Unable to connect to Monday.com")
    st.exception(e)
    st.stop()

# ==============================
# Data Quality
# ==============================

missing_values = (
    deals.isna().sum().sum() +
    workorders.isna().sum().sum()
)

# ==============================
# Business Overview
# ==============================

st.subheader("📈 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Deals Loaded", len(deals))
col2.metric("Work Orders Loaded", len(workorders))
col3.metric("Missing Values", missing_values)
col4.metric("Data Sources", "2 Boards")

st.info(f"""
### 📊 Data Quality Report

- ✅ Deals Loaded: **{len(deals)}**
- ✅ Work Orders Loaded: **{len(workorders)}**
- ✅ Missing Values Found: **{missing_values}**
- ✅ Missing values handled gracefully
- ✅ Date fields normalized where possible
- ✅ Live data fetched dynamically from Monday.com
""")

st.divider()

# ==============================
# Charts
# ==============================

st.subheader("📊 Business Dashboard")

chart1, chart2 = st.columns(2)

with chart1:

    status_column = next((c for c in deals.columns if "status" in c.lower()), None)

    if status_column:
        fig = px.pie(
            deals,
            names=status_column,
            title="Deals Status Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No status column found in Deals board.")

with chart2:

    status_column = next((c for c in workorders.columns if "status" in c.lower()), None)

    if status_column:
        fig = px.pie(
            workorders,
            names=status_column,
            title="Work Orders Status Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No status column found in Work Orders board.")

st.divider()

# ==============================
# Board Data
# ==============================

tab1, tab2 = st.tabs(["📋 Deals Board", "🛠 Work Orders Board"])

with tab1:
    st.dataframe(deals, use_container_width=True)

with tab2:
    st.dataframe(workorders, use_container_width=True)

st.divider()

# ==============================
# Leadership Update
# ==============================

st.subheader("📑 Leadership Update")

if st.button("Generate Leadership Update"):

    with st.spinner("Preparing executive summary..."):

        report = leadership_summary(deals, workorders)

    st.success("Leadership Update Generated")

    st.markdown(report)

    # ==============================
# Executive Insights
# ==============================

st.subheader("🧠 Executive Insights")

if st.button("Generate Executive Insights"):

    with st.spinner("Analyzing business performance..."):

        insights = ask_ai("""
You are the CEO's Business Intelligence Assistant.

Generate a concise executive summary.

Include:

1. Overall Business Health Score (/10)

2. Strongest Business Area

3. Weakest Business Area

4. Biggest Operational Risk

5. Pipeline Health

6. Data Quality Issues

7. Top 3 Recommendations

Keep the response under 250 words.
""", deals, workorders)

    st.success("Executive Insights Generated")

    st.markdown(insights)

st.divider()

# ==============================
# AI Chat
# ==============================

st.subheader("💬 Ask Business Questions")

st.markdown("""
Example Questions:

- How is our sales pipeline?
- Which sector performs best?
- Show operational risks.
- Prepare a leadership update.
- Which work orders are delayed?
""")

question = st.chat_input("Ask a founder-level business question...")

if question:

    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Analyzing business data..."):
        answer = ask_ai(question, deals, workorders)

    with st.chat_message("assistant"):
        st.write(answer)