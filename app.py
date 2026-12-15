import streamlit as st
import polars as pl
import plotly.express as px

st.set_page_config(
    page_title="Digitalization in Central Asia",
    page_icon="🌐",
    layout="wide"
)

central_asia = pl.read_csv("central_asia_cleaned.csv")

st.title("Digitalization in Central Asia")
st.markdown("An analysis of internet accessibility and digital freedom in Central Asia from 2000 to 2025.")

st.header('2. Rise of Digitalization')

st.subheader('2.1 Internet Usage')

fig_internet = px.line(
    central_asia,
    x="Year",
    y="Internet Usage",
    color="Country Name",
    title="Internet Adoption in Central Asia",
    markers=True,
    labels={"Internet Usage": "Population Using Internet (%)"},
    template="plotly_white"
)

st.plotly_chart(fig_internet, theme=None)

st.subheader('2.2 Mobile Subs')

fig_mobile = px.line(
    central_asia,
    x="Year",
    y="Mobile Subscriptions",
    color="Country Name",
    title="Mobile Cellular Adoption in Central Asia",
    labels={"Mobile Subscriptions": "Subscriptions per 100 People"},
    template="plotly_white",
    markers=True
)

st.plotly_chart(fig_mobile, theme=None)

st.subheader('2.3 Broadband Subs')

fig_broadband = px.line(
    central_asia,
    x="Year",
    y="Broadband Subscriptions",
    color="Country Name",
    title="Fixed Broadband Adoption in Central Asia",
    labels={"Broadband Subscriptions": "Subscriptions per 100 People"},
    template="plotly_white",
    markers=True
)

st.plotly_chart(fig_broadband, theme=None)

st.header('3. Changes in Digital Censorship')

st.subheader('3.1 Internet Filters')

fig_filtering = px.line(
    central_asia,
    x="Year",
    y="Internet Filtering",
    color="Country Name",
    title="Government Internet Filtering in Central Asia",
    labels={"Internet Filtering": "Internet Filtering Score"},
    template="plotly_white",
    markers=True
)

st.plotly_chart(fig_filtering, theme=None)

st.subheader('3.2 Social Media Censorship')

fig_censorship = px.line(
    central_asia,
    x="Year",
    y="Social Media Censorship",
    color="Country Name",
    title="Government Social Media Censorship in Central Asia",
    labels={"Social Media Censorship": "Social Media Censorship Score"},
    template="plotly_white",
    markers=True
)

st.plotly_chart(fig_censorship, theme=None)

st.subheader('3.3 Social Media Monitoring')

fig_monitoring = px.line(
    central_asia,
    x="Year",
    y="Social Media Monitoring",
    color="Country Name",
    title="Government Social Media Monitoring in Central Asia",
    labels={"Social Media Monitoring": "Social Media Monitoring Score"},
    template="plotly_white",
    markers=True
)

st.plotly_chart(fig_monitoring, theme=None)

st.subheader('3.4 Internet Shutdowns')

fig_shutdowns = px.line(
    central_asia,
    x="Year",
    y="Internet Shutdowns",
    color="Country Name",
    title="Government Internet Shutdowns in Central Asia",
    labels={"Internet Shutdowns": "Internet Shutdown Score"},
    template="plotly_white",
    markers=True
)

st.plotly_chart(fig_shutdowns, theme=None)

st.header('4. Does Connectivity Equal Freedom?')

st.subheader('4.1 Internet Usage vs. Internet Filtering')

connectivity = central_asia.drop_nulls("Internet Usage")

fig_connectivity_filtering = px.scatter(
    connectivity,
    x="Internet Usage",
    y="Internet Filtering",
    color="Country Name",
    hover_data=["Year"],
    title="Internet Usage vs. Government Internet Filtering",
    labels={
        "Internet Usage": "Population Using Internet (%)",
        "Internet Filtering": "Internet Filtering Score"
    },
    template="plotly_white"
)

st.plotly_chart(fig_connectivity_filtering, theme=None)

st.subheader('4.2 Internet Usage vs. Social Media Censorship')

fig_connectivity_censorship = px.scatter(
    connectivity,
    x="Internet Usage",
    y="Social Media Censorship",
    color="Country Name",
    hover_data=["Year"],
    title="Internet Usage vs. Government Social Media Censorship",
    labels={
        "Internet Usage": "Population Using Internet (%)",
        "Social Media Censorship": "Social Media Censorship Score"
    },
    template="plotly_white"
)

st.plotly_chart(fig_connectivity_censorship, theme=None)

st.subheader('4.3 Internet Usage vs. Social Media Monitoring')

fig_connectivity_monitoring = px.scatter(
    connectivity,
    x="Internet Usage",
    y="Social Media Monitoring",
    color="Country Name",
    hover_data=["Year"],
    title="Internet Usage vs. Government Social Media Monitoring",
    labels={
        "Internet Usage": "Population Using Internet (%)",
        "Social Media Monitoring": "Social Media Monitoring Score"
    },
    template="plotly_white"
)

st.plotly_chart(fig_connectivity_monitoring, theme=None)

st.subheader('4.4 Correlation Analysis by Country')

correlations = connectivity.group_by("Country Name").agg(
    pl.corr("Internet Usage", "Internet Filtering").alias("Filtering"),
    pl.corr("Internet Usage", "Social Media Censorship").alias("Censorship"),
    pl.corr("Internet Usage", "Social Media Monitoring").alias("Monitoring"),
    pl.corr("Internet Usage", "Internet Shutdowns").alias("Shutdowns")
).sort("Country Name")

st.dataframe(correlations)

st.header('5. Comparative Analysis of Digital Control')

st.subheader('5.1 Digital Control')

control_indicators = [
    "Internet Filtering",
    "Internet Shutdowns",
    "Social Media Shutdowns",
    "Social Media Monitoring",
    "Social Media Censorship",
    "Government Misinformation",
    "Political Arrests"
]

control_2025 = central_asia.filter(
    pl.col("Year") == 2025
).select(["Country Name"] + control_indicators)

fig_control = px.imshow(
    control_2025.select(control_indicators).to_numpy(),
    x=control_indicators,
    y=control_2025["Country Name"].to_list(),
    color_continuous_scale="RdYlGn",
    color_continuous_midpoint=0,
    text_auto=".2f",
    aspect="auto",
    title="Government Digital Control in Central Asia (2025)",
    labels={"color": "DSP Score"}
)

st.plotly_chart(fig_control, theme=None)

st.subheader('5.2 Changes in Digital Control')

control_2000 = central_asia.filter(
    pl.col("Year") == 2000
).select(["Country Name"] + control_indicators)

control_comparison = control_2025.join(
    control_2000,
    on="Country Name",
    suffix="_2000"
)

control_change = control_comparison.select(
    ["Country Name"] +
    [
        (pl.col(indicator) - pl.col(indicator + "_2000")).alias(indicator)
        for indicator in control_indicators
    ]
)

fig_control_change = px.imshow(
    control_change.select(control_indicators).to_numpy(),
    x=control_indicators,
    y=control_change["Country Name"].to_list(),
    color_continuous_scale="RdYlGn",
    color_continuous_midpoint=0,
    text_auto=".2f",
    aspect="auto",
    title="Changes in Government Digital Control (2000–2025)",
    labels={"color": "Change in DSP Score"}
)

st.plotly_chart(fig_control_change, theme=None)

with st.expander("View cleaned dataset"):
    st.dataframe(central_asia)
