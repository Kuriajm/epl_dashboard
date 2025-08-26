import streamlit as st
import plotly.express as px
from epl_data import fetch_standings

# Page Config
st.set_page_config(page_title="EPL Dashboard", layout="wide")

st.title("🏆 English Premier League Dashboard")

# ✅ Cache data for 10 minutes to reduce API calls
@st.cache_data(ttl=600)
def load_data():
    return fetch_standings()

# Load Data
try:
    df = load_data()
    st.success("✅ Data loaded successfully!")
except Exception as e:
    st.error(f"❌ Could not load EPL data: {e}")
    st.stop()

# ✅ Tabs: Standings + Analytics
tab1, tab2 = st.tabs(["📊 Standings", "📈 Analytics"])

with tab1:
    st.subheader("Premier League Standings")

    # ✅ Stylish Table like Google EPL
    def style_table(df):
        def highlight(row):
            if row["Pos"] <= 4:
                return ["background-color: #d4edda"] * len(row)  # green for Top 4
            elif row["Pos"] >= len(df) - 2:
                return ["background-color: #f8d7da"] * len(row)  # red for relegation
            return [""] * len(row)

        return df.style.apply(highlight, axis=1).set_properties(**{
            "text-align": "center"
        })

    st.dataframe(style_table(df), use_container_width=True, height=600)

with tab2:
    st.subheader("Analytics")

    # ✅ Chart 1: Goals Scored (descending)
    df_gf = df.sort_values("GF", ascending=False)
    fig_gf = px.bar(df_gf, x="Team", y="GF", text="GF", color="GF",
                    title="🥅 Goals Scored (High → Low)", height=400)
    fig_gf.update_traces(textposition="outside")
    fig_gf.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig_gf, use_container_width=True)

    # ✅ Chart 2: Goals Conceded (ascending)
    df_ga = df.sort_values("GA", ascending=True)
    fig_ga = px.bar(df_ga, x="Team", y="GA", text="GA", color="GA",
                    title="🚫 Goals Conceded (Low → High)", height=400)
    fig_ga.update_traces(textposition="outside")
    fig_ga.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig_ga, use_container_width=True)

        # ✅ Chart 3: Goal Difference (descending)
    df_gd = df.sort_values("GD", ascending=False)
    fig_gd = px.bar(df_gd, x="Team", y="GD", text="GD", color="GD",
                    title="📊 Goal Difference (High → Low)", height=400,
                    color_continuous_scale=["red", "orange", "green"])
    fig_gd.update_traces(textposition="outside")
    fig_gd.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig_gd, use_container_width=True)


# ✅ Footer
st.markdown(
    """
    <hr>
    <div style='text-align: center;'>
        ⚽ Built with ❤️ by Kuria | Data from <a href="https://www.football-data.org/" target="_blank">Football-Data.org</a>
    </div>
    """,
    unsafe_allow_html=True
)
