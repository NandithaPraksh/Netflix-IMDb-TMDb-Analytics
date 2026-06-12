import streamlit as st
import pandas as pd

df = pd.read_csv(r"Data/netflix_titles.csv")

st.set_page_config(
    page_title="Netflix Content Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)


# Header
st.title(" Netflix Content Analytics Dashboard")
st.write("""
This project analyzes Netflix content using Netflix, IMDb and TMDb datasets.
The analysis explores content growth, ratings, audience engagement,
country-wise performance and correlation between rating platforms.
""")
total_titles = len(df)
movies = (df['type']== "Movie").sum()
tvshows = (df['type']== "TV Show").sum()
countries= df['country'].nunique()

col1 ,col2,col3,col4= st.columns(4)
col1.metric("Total Titles",total_titles)
col2.metric("Movies",movies)
col3.metric('TV-Shows',tvshows)
col4.metric("Countries",countries)


# Sidebar
analysis = st.sidebar.radio("Choose Analysis",
                            [
                                "Overview",
                                'Genre Analytics',
                                "IMDb Analytics",
                                "Correlation Analytics",
                                "Dataset Preview",
                            
                            ])
if analysis == "Overview":
    st.header("Netflix Overview")
    st.subheader("Movies vs TV Shows Distribution")
    st.image(r"images/movies_vs_tvshows.png")
    st.info("""
    Movies constitute the majority of Netflix content.
    """)
    st.subheader("Yearly Growth of TV Shows")
    st.image(r"images/tvshow_growth_trend.png")
    st.info("""
    Netflix experienced significant TV show growth.
    """)
    st.subheader("Content Rating Distribution")
    st.image(r"images/content_rating_distribution.png")
    st.info("""
    TV-MA emerged as the most common content rating
    on Netflix.
    """)
elif analysis == "Genre Analytics":
    st.header("Genre Analytics")
    st.subheader("Audience Engagement Trends by Genre (2015–2020)")
    st.image(r"images/genre_engagement_trend.png")
    st.info("""
    This analysis tracks audience engagement trends across
    major movie genres using IMDb vote counts.

    Action & Adventure titles maintained consistently high
    engagement, while other genres experienced fluctuations
    in popularity over time.
    """)
elif analysis == "IMDb Analytics":
    st.header("IMDb Analytics")
    st.subheader("Top Countries by Average IMDb Score")
    st.image(r"images/top_countries_imdbtv-show.png")
    st.subheader("Top South Korean TV Shows")
    st.image(r"images/korean_tvshows_imdb.png")
    st.subheader("Most Popular Movies")
    st.image(r"images/most_popularegyptian_movies.png")
elif analysis == "Correlation Analytics":
    st.header("Correlation Analysis")
    st.subheader("IMDb vs TMDb Correlation")
    st.image(r"images/imdb_tmdb_correlation.png")
    st.info("""
    A correlation of approximately 0.63 was observed.
    """)
elif analysis == "Dataset Preview":
    st.header("Dataset Information")
    st.write("Rows:",df.shape[0])
    st.write("Columns:",df.shape[1])
    search = st.text_input("Search Netflix Title")
    if search:
        result = df[df['title'].str.contains(search,case =False,na = False)]
        st.dataframe(result)
    else:
        st.dataframe(df.head(20))
st.markdown("---")
st.header("About Project")
st.success("""
 Movies dominate Netflix's catalog.
 TV-MA is the most common content rating.
 South Korean TV shows received high audience ratings.
 Genre engagement trends changed significantly over time.
 IMDb and TMDb ratings show a positive correlation (~0.63).
""")
st.caption("""
           Netflix Content Analytics Dashboard | Built by Nanditha Prakash using Python, Pandas, Streamlit, IMDb and TMDb Data""")