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
    "1.intro": """After the collapse of the Soviet Union in 1991, Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, and Uzbekistan developed into more distinct states through changes in politics and their economies. Over the last 25 years (2000–2025), Central Asia has experienced a period of technological advancement in which all five countries have promoted digital development, but the rates at which countries have increased internet availability vary throughout the region. (Article 1)

While increased internet accessibility brings many positive benefits, such as improved communication, the spread of knowledge, and self-expression, it also provides governments with a means of control. Central Asian governments have different mechanisms, including limited participation, outputs legitimation, regime discourse, and targeted repression. (Article 4) My question in this project is whether the recent increase in technology, specifically internet access, has been accompanied by greater or lesser freedom of online expression.

My project will look at the relationship between internet access and digital government control from 2000 to 2025 using data from the World Bank and the Digital Society Project. (Datasets 1–4) The Digital Society Project dataset was developed specifically to allow systematic comparisons of online political activity across countries, making it suitable for this analysis. (Article 3) Through graphs and visualizations, I will examine whether increased internet access has been accompanied by greater freedom of online expression across the five Central Asian countries: Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, and Uzbekistan.""",

    "2.intro": """This section analyzes internet usage, mobile cellular subscriptions, and fixed broadband subscriptions.""",

    "2.1": """This visualization shows how internet access has increased across Central Asia. It gives us a context for examining if increased accessibility led to changes in freedom of online expression.""",

    "2.2": """This visualization measures mobile cellular subscriptions per 100 people. The overall growth shows the increase of mobile connectivity across the region, allowing for increased communication and information spread.""",

    "2.3": """This visualization measures fixed broadband subscriptions per 100 people. These differences demonstrate that digital development has not followed a uniform trajectory across Central Asia. While Kazakhstan was an early leader in digital connectivity, Uzbekistan has experienced particularly significant recent growth in broadband infrastructure.""",

    "2.takeaway": """All of the graphs show increased digital development throughout Central Asia, but increased technological access does not imply whether citizens have greater freedom to express themselves online.""",

    "3.intro": """This section looks at how governments have regulated the use of these technologies. The four scores from the Digital Society Project are used to analyze different forms of digital control.""",

    "3.scores": """For the four indicators used in this section:

Lower scores imply greater government restrictions.

Higher scores imply fewer government restrictions.

A score of zero does not imply the absence of censorship.""",

    "3.1": """This score measures how frequently governments restrict access to websites containing political information.

Between 2000 and 2025, Kazakhstan, Tajikistan, Turkmenistan, and Kyrgyzstan experienced overall declines in their internet filtering scores, while Turkmenistan experienced very restrictive internet filtering, reaching a score of approximately -3.09 in 2025.

On the other hand, Uzbekistan experienced improvements in its filtering score after 2016, while also having growth in internet accessibility. This tells us that the changes in digital censorship are not the same throughout Central Asia.""",

    "3.2": """This score measures how much governments restricted political content on social media.

Kyrgyzstan experienced a large decline in its score from 2000 to 2025, while Turkmenistan had the lowest score in 2025.

This tells us that increased access to social media does not necessarily mean citizens have greater freedom to express their political opinions.""",

    "3.3": """This score measures how much governments monitor political content on social media.

All five countries experienced declines in their scores between 2000 and 2025, with Kyrgyzstan and Tajikistan experiencing large declines while Uzbekistan remained relatively the same.

Although monitoring does not directly remove online content, citizens may be less willing to express their political opinions if they know the government is monitoring them due to fear or other reasons.""",

    "3.4": """This score measures how frequently governments shut down access to the internet.

This is another form of digital control in which governments can restrict access to all communication and information instead of just specific things.""",

    "3.takeaway": """The graphs show that government restrictions on technology have generally increased throughout Central Asia, but the types and extent of restrictions are different between countries. This aligns with the idea that Central Asian governments have different approaches to digital control (Article 2).""",

    "4.intro": """This section looks at the actual relationship between internet access and digital freedom through scatterplots and correlation.""",

    "4.1": """Kazakhstan, Tajikistan, and Turkmenistan show negative relationships between internet usage and internet filtering scores.

On the other hand, Uzbekistan shows a positive relationship overall. This tells us that increased internet accessibility does not always have to be accompanied by increased internet filtering.""",

    "4.2": """Kazakhstan, Tajikistan, Turkmenistan, and Kyrgyzstan show a negative correlation between internet usage and social media censorship scores, while Uzbekistan has a positive correlation. This shows how the relationship between internet access and freedom of expression on social media varies between the countries.""",

    "4.3": """All five countries show a negative correlation between internet usage and social media monitoring scores.

This connects to the ideas that governments can allow citizens to have greater access to online platforms while still monitoring their activities to maintain political control (Article 4).""",

    "4.4": """This table uses Pearson correlation coefficients to measure the relationship between internet usage and the four DSP scores. Negative correlations imply that increased internet access is associated with increased government restrictions.

Of the 20 correlations, 16 of them are negative. Uzbekistan has the most positive correlations, highlighting how the relationship between internet access and digital control is very different across the five countries.""",

    "4.takeaway": """The graphs and correlation table show that increased internet access has for the most part not been accompanied by increased digital freedom throughout Central Asia.

Additionally, we cannot say that these graphs establish a causal relationship though, because there can be many confounding variables that I did not have the means to address in this research such as political or economic events that skewed data for one of the countries. We can say that we do see correlation though.""",

    "5.intro": """This section compares forms of digital government control across the five Central Asian countries using a heatmap and looks at how they have changed from 2000 to 2025.""",

    "5.1": """This heatmap shows the scores for forms of digital control in 2025, with lower scores implying greater government restrictions.

Turkmenistan has the lowest scores across five of the seven indicators, while Kyrgyzstan has the highest scores across six of them.""",

    "5.2": """This heatmap shows the changes in digital control scores from 2000 to 2025. Negative values imply increased government restrictions, while positive values imply decreased restrictions.

In the 35 scores, 31 are negative scores, but Uzbekistan is very different from the other countries, showing positive scores in internet filtering, government misinformation, and political arrest scores.

Kyrgyzstan is also interesting because, despite having relatively high scores compared to the other countries in 2025, it experienced large declines in several areas. This connects to how Kyrgyzstan had a less regulated online environment in the past that allowed for online forum and journalism (Article 5)""",

    "5.takeaway": """Although digital government restrictions have generally increased throughout Central Asia, the changes are pretty different between the five countries. Kyrgyzstan shows how a historically less regulated digital environment can become more restrictive, while Uzbekistan shows how increased digital access can occur alongside improvements in certain areas of digital freedom.""",

    "6.conclusion": """My project's goal was to see whether increased internet accessibility in Central Asia has been accompanied by changes in freedom of online expression, and how this relationship varied across Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, and Uzbekistan.

The graphs show that digital access has increased greatly since 2000 in Central Asia, but this growth has not necessarily been met with increases in digital freedom. The correlation table highlights a predominantly negative relationship between internet usage and Digital Society Project scores, which suggests that increased access has often coincided with increased government restrictions.

While this trend generally applies across the Central Asian countries I analyzed, it varies between the five. Kyrgyzstan historically had a comparatively less regulated digital environment but has seen large increases in government monitoring and censorship. (Article 5) Uzbekistan shows a contrasting pattern in which increased access to digital media has coincided with improvements in some indicators of government restrictions.

These ideas align with the argument in Article 2 that Central Asian governments have differing approaches to digital repression. Overall, while my analysis does not establish causation, it helps us understand the relationship between internet access and freedom of online expression.""",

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
    show_analysis("1.intro")

if page in ("Full report", sections[1]):
    st.header('2. Rise of Digital Access')
    show_analysis("2.intro")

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

    st.subheader('2.2 Mobile Subscriptions')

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

    st.subheader('2.3 Broadband Subscriptions')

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
    st.markdown("**Section 2 — Key Takeaway**")
    show_analysis("2.takeaway")

if page in ("Full report", sections[2]):
    st.header('3. Changes in Digital Censorship')
    show_analysis("3.intro")
    st.subheader("Understanding the Digital Society Project Scores")
    show_analysis("3.scores")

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
    st.markdown("**Section 3 — Key Takeaway**")
    show_analysis("3.takeaway")

if page in ("Full report", sections[3]):
    st.header('4. Does Connectivity Equal Freedom?')
    show_analysis("4.intro")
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
    st.markdown("**Section 4 — Key Takeaway**")
    show_analysis("4.takeaway")

if page in ("Full report", sections[4]):
    st.header('5. Takeaways')
    show_analysis("5.intro")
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
    st.markdown("**Section 5 — Key Takeaway**")
    show_analysis("5.takeaway")

if page in ("Full report", sections[5]):
    st.header('6. Conclusion')
    show_analysis("6.conclusion")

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
