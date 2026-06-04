import streamlit as st
import pandas as pd

# ==========================
# PAGE CONFIGURATION
# ==========================
st.set_page_config(
    page_title="Cricket Player Statistics Dashboard",
    page_icon="🏏",
    layout="wide"
)

# ==========================
# LOAD DATASET
# ==========================
df = pd.read_csv("data/players.csv")

# Convert Avg column to numeric
df["Avg"] = pd.to_numeric(df["Avg"], errors="coerce")

# ==========================
# TITLE
# ==========================
st.title("🏏 Cricket Player Statistics Dashboard")
st.markdown("Analyze and visualize cricket player performance statistics.")

# ==========================
# KEY METRICS
# ==========================
st.subheader("📈 Key Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Highest Run Scorer",
        df.loc[df["Runs"].idxmax(), "Player"]
    )

with col2:
    st.metric(
        "Highest Batting Average",
        df.loc[df["Avg"].idxmax(), "Player"]
    )

with col3:
    st.metric(
        "Highest Strike Rate",
        df.loc[df["SR"].idxmax(), "Player"]
    )

st.divider()

# ==========================
# PLAYER ANALYSIS
# ==========================
st.subheader("🔍 Player Analysis")

player = st.selectbox(
    "Select a Player",
    sorted(df["Player"].unique())
)

player_data = df[df["Player"] == player]

st.write(f"### Statistics of {player}")
st.dataframe(player_data, use_container_width=True)

st.divider()

# ==========================
# TOP RUN SCORERS
# ==========================
st.subheader("🏏 Top 10 Run Scorers")

top_runs = (
    df.sort_values(by="Runs", ascending=False)
      .head(10)
)

st.bar_chart(
    top_runs.set_index("Player")["Runs"]
)

st.divider()

# ==========================
# TOP BATTING AVERAGES
# ==========================
st.subheader("📊 Top 10 Batting Averages")

top_avg = (
    df.sort_values(by="Avg", ascending=False)
      .head(10)
)

st.bar_chart(
    top_avg.set_index("Player")["Avg"]
)

st.divider()

# ==========================
# TOP STRIKE RATES
# ==========================
st.subheader("⚡ Top 10 Strike Rates")

top_sr = (
    df.sort_values(by="SR", ascending=False)
      .head(10)
)

st.bar_chart(
    top_sr.set_index("Player")["SR"]
)

st.divider()

# ==========================
# TOP FOURS
# ==========================
st.subheader("🏏 Top 10 Players With Most Fours")

top_fours = (
    df.sort_values(by="4s", ascending=False)
      .head(10)
)

st.bar_chart(
    top_fours.set_index("Player")["4s"]
)

st.divider()

# ==========================
# TOP SIXES
# ==========================
st.subheader("🚀 Top 10 Players With Most Sixes")

top_sixes = (
    df.sort_values(by="6s", ascending=False)
      .head(10)
)

st.bar_chart(
    top_sixes.set_index("Player")["6s"]
)

st.divider()

# ==========================
# RUNS VS STRIKE RATE
# ==========================
st.subheader("📈 Runs vs Strike Rate")

scatter_data = df[["Runs", "SR"]]

st.scatter_chart(
    scatter_data,
    x="Runs",
    y="SR"
)

st.divider()

# ==========================
# FULL DATASET
# ==========================
st.subheader("📄 Full Dataset")

st.dataframe(
    df,
    use_container_width=True
)

# ==========================
# FOOTER
# ==========================
st.markdown("---")
st.caption(
    "Built using Python, Pandas, Matplotlib and Streamlit"
)