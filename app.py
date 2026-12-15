import streamlit as st
import polars as pl
import plotly.express as px

st.set_page_config(
    page_title="Digitalization in Central Asia",
    page_icon="🌐",
    layout="wide"
)

central_asia = pl.read_csv("central_asia_cleaned.csv")

analysis = {
    "2.1": """

""",
    "2.2": """

""",
    "2.3": """

""",
    "3.1": """

""",
    "3.2": """

""",
    "3.3": """

""",
    "3.4": """

""",
    "4.1": """

""",
    "4.2": """

""",
    "4.3": """

""",
    "4.4": """

""",
    "5.1": """

""",
    "5.2": """

""",
}

sections = [
    "1. Introduction",
    "2. Rise of Digital Access",
    "3. Changes in Digital Censorship",
    "4. Does Connectivity Equal Freedom?",
    "5. Takeaways",
    "6. Conclusion",
    "7. Bibliography / Works Cited",
]

st.sidebar.title("Contents")
page = st.sidebar.radio("Read the report", ["Full report"] + sections)
st.sidebar.caption("MELC C26 · 2000–2025")

st.title("Digitalization in Central Asia")
st.caption("MELC C26")


def show_analysis(section):
    if analysis[section].strip():
        st.markdown(analysis[section])

if page in ("Full report", sections[0]):
    st.header('1. Introduction')
    st.markdown("""After the collapse of the Soviet Union in 1991, Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, and Uzbekistan developed into more distinct states through changes in politics and their economies. Over the last 25 years (2000–2025), Central Asia has experienced a period of technological advancement in which all five countries have promoted digital development, but the rates at which countries have increased internet availability vary throughout the region. (Article 1)

While increased internet accessibility brings many positive benefits, such as improved communication, the spread of knowledge, and self-expression, it also provides governments with a means of control. Central Asian governments have different mechanisms, including limited participation, outputs legitimation, regime discourse, and targeted repression. (Article 4) My question in this project is whether the recent increase in technology, specifically internet access, has been accompanied by greater or lesser freedom of online expression.

My project will look at the relationship between internet access and digital government control from 2000 to 2025 using data from the World Bank and the Digital Society Project. (Datasets 1–4) The Digital Society Project dataset was developed specifically to allow systematic comparisons of online political activity across countries, making it suitable for this analysis. (Article 3) Through graphs and visualizations, I will examine whether increased internet access has been accompanied by greater freedom of online expression across the five Central Asian countries: Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, and Uzbekistan.""")

if page in ("Full report", sections[1]):
    st.header('2. Rise of Digital Access')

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
    show_analysis("2.1")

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
    show_analysis("2.2")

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
    show_analysis("2.3")

if page in ("Full report", sections[2]):
    st.header('3. Changes in Digital Censorship')
    st.caption('For these DSP indicators, lower scores indicate greater government restrictions. See Dataset Documentation.')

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
    show_analysis("3.1")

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
    show_analysis("3.2")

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
    show_analysis("3.3")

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
    show_analysis("3.4")

if page in ("Full report", sections[3]):
    st.header('4. Does Connectivity Equal Freedom?')
    st.caption('Each scatterplot point represents a country-year. Negative correlations indicate that greater internet usage is associated with more restrictive practices, not that it causes them.')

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
    show_analysis("4.1")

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
    show_analysis("4.2")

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
    show_analysis("4.3")

    st.subheader('4.4 Correlation Analysis by Country')

    correlations = connectivity.group_by("Country Name").agg(
        pl.corr("Internet Usage", "Internet Filtering").alias("Filtering"),
        pl.corr("Internet Usage", "Social Media Censorship").alias("Censorship"),
        pl.corr("Internet Usage", "Social Media Monitoring").alias("Monitoring"),
        pl.corr("Internet Usage", "Internet Shutdowns").alias("Shutdowns")
    ).sort("Country Name")

    st.dataframe(correlations)
    show_analysis("4.4")

if page in ("Full report", sections[4]):
    st.header('5. Takeaways')
    st.caption('Compare scores across countries or years within the same indicator; DSP indicators have separate scales.')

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
    show_analysis("5.1")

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
    show_analysis("5.2")

if page in ("Full report", sections[5]):
    st.header('6. Conclusion')
    st.markdown("""My project's goal was to see whether increased internet accessibility in Central Asia has been accompanied by changes in freedom of online expression, and how this relationship varied across Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, and Uzbekistan.

The graphs show that digital access has increased greatly since 2000 in Central Asia, but this growth has not necessarily been met with increases in digital freedom. The correlation table highlights a predominantly negative relationship between internet usage and Digital Society Project scores, which suggests that increased access has often coincided with increased government restrictions.

While this trend generally applies across the Central Asian countries I analyzed, it varies between the five. Kyrgyzstan historically had a comparatively less regulated digital environment but has seen large increases in government monitoring and censorship. (Article 5) Uzbekistan shows a contrasting pattern in which increased access to digital media has coincided with improvements in some indicators of government restrictions.

These ideas align with the argument in Article 2 that Central Asian governments have differing approaches to digital repression. Overall, while my analysis does not establish causation, it helps us understand the relationship between internet access and freedom of online expression.""")

if page in ("Full report", sections[6]):
    st.header('7. Bibliography / Works Cited')
    st.markdown("""### Scholarly sources

**Article 1**  
Muratbekova, Albina. “Digitalization in Central Asia: Progress and Potential.” *Digital Diplomacy in the OSCE Region: From Theory to Practice*, edited by Erman Akıllı, Burak Güneş, and Oğuz Güner, Springer, 2024, pp. 33–44.  
[https://doi.org/10.1007/978-3-031-50966-7_4](https://doi.org/10.1007/978-3-031-50966-7_4)

**Article 2**  
Knox, Colin, and Bakhytzhan Kurmanov. “Variegated Digital State Repression in Central Asia.” *Swiss Political Science Review*, vol. 31, no. 3, 2025, pp. 389–405.  
[https://doi.org/10.1111/spsr.12644](https://doi.org/10.1111/spsr.12644)

**Article 3**  
Mechkova, Valeriya, et al. “Measuring Online Political Activity: Introducing the Digital Society Project Dataset.” *Journal of Information Technology & Politics*, vol. 22, no. 3, 2025, pp. 279–295.  
[https://doi.org/10.1080/19331681.2024.2350495](https://doi.org/10.1080/19331681.2024.2350495)

**Article 4**  
Kurmanov, Bakhytzhan, and Colin Knox. “Digital Activism and Authoritarian Legitimation in Post-Soviet Central Asia.” *The Information Society*, vol. 40, no. 5, 2024, pp. 343–360.  
[https://doi.org/10.1080/01972243.2024.2374714](https://doi.org/10.1080/01972243.2024.2374714)

**Article 5**  
Srinivasan, Ramesh, and Adam Fish. “Internet Authorship: Social and Political Implications within Kyrgyzstan.” *Journal of Computer-Mediated Communication*, vol. 14, no. 3, 2009, pp. 559–580.  
[https://doi.org/10.1111/j.1083-6101.2009.01453.x](https://doi.org/10.1111/j.1083-6101.2009.01453.x)

### Data sources and documentation

**Dataset 1 — Internet Usage**  
World Bank. “Individuals Using the Internet (% of Population).” *World Development Indicators*, data from the International Telecommunication Union.  
[World Bank indicator](https://data.worldbank.org/indicator/IT.NET.USER.ZS)

**Dataset 2 — Mobile Subscriptions**  
World Bank. “Mobile Cellular Subscriptions (per 100 People).” *World Development Indicators*, data from the International Telecommunication Union.  
[World Bank indicator](https://data.worldbank.org/indicator/IT.CEL.SETS.P2)

**Dataset 3 — Fixed Broadband Subscriptions**  
World Bank. “Fixed Broadband Subscriptions (per 100 People).” *World Development Indicators*, data from the International Telecommunication Union.  
[World Bank indicator](https://data.worldbank.org/indicator/IT.NET.BBND.P2)

**Dataset 4 — Digital Society Project**  
Mechkova, Valeriya, et al. *Digital Society Project Dataset v8*. Digital Society Project, 2026.  
[Digital Society Project data](https://digitalsocietyproject.org/data/)

**Dataset Documentation — Digital Society Project Codebook**  
Digital Society Project. *Digital Society Project Codebook v8*. 2026.  
[Codebook v8](https://digitalsocietyproject.org/wp-content/uploads/2026/03/DSP-Codebook-v8.pdf)""")

if page in ("Full report", sections[6]):
    with st.expander("View cleaned dataset"):
        st.dataframe(central_asia)
        st.download_button("Download cleaned CSV", data=central_asia.write_csv(), file_name="central_asia_cleaned.csv", mime="text/csv")
