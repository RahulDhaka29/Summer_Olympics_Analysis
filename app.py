import streamlit as st
import pandas as pd
import preprocessor, helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Olympics Dashboard | By Rahul",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- ENHANCED CUSTOM CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap');

* {
    font-family: 'Poppins', sans-serif;
}

/* Animated gradient background */
.main .block-container {
    background: linear-gradient(-45deg, #f5f7fa, #e8f4f8, #f0f8ff, #e6f2ff);
    background-size: 400% 400%;
    animation: gradientShift 20s ease infinite;
    padding-top: 2rem;
    padding-bottom: 3rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Enhanced Sidebar with Olympic Theme */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e3c72 0%, #2a5298 50%, #1e3c72 100%);
    border-right: none;
    box-shadow: 4px 0 20px rgba(0,0,0,0.15);
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] h1 {
    font-weight: 800;
    color: #ffffff !important;
    text-shadow: 3px 3px 6px rgba(0,0,0,0.5);
    margin-bottom: 1.5rem;
    font-size: 2rem;
    background: linear-gradient(135deg, #ffffff 0%, #f0f0f0 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    filter: drop-shadow(0 0 10px rgba(255,255,255,0.3));
}

[data-testid="stSidebar"] .stMarkdown p {
    color: #ffffff !important;
    font-weight: 500 !important;
}

/* Sidebar navigation with Olympic rings colors */
div[role="radiogroup"] label {
    font-size: 1rem;
    font-weight: 600;
    color: #ffffff !important;
    background: rgba(255, 255, 255, 0.1);
    border: 2px solid rgba(255, 255, 255, 0.2);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.75rem;
    display: block;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    cursor: pointer;
    backdrop-filter: blur(10px);
}

div[role="radiogroup"] label:hover {
    background: rgba(0, 129, 200, 0.3);
    border-color: #0081C8;
    color: #ffffff !important;
    transform: translateX(5px);
    box-shadow: 0 4px 15px rgba(0, 129, 200, 0.4);
}

div[role="radiogroup"] [aria-checked="true"] {
    background: linear-gradient(135deg, #0081C8 0%, #00A3E0 100%) !important;
    color: #FFFFFF !important;
    border-color: #0081C8 !important;
    transform: translateX(5px);
    box-shadow: 0 6px 20px rgba(0, 129, 200, 0.6);
}

div[role="radiogroup"] [aria-checked="true"]:hover {
    background: linear-gradient(135deg, #006BA6 0%, #0081C8 100%) !important;
    box-shadow: 0 8px 25px rgba(0, 129, 200, 0.7);
}

div[role="radiogroup"] label div {
    color: #ffffff !important;
}

/* Sidebar info box */
[data-testid="stSidebar"] .element-container .stAlert {
    background: rgba(255, 255, 255, 0.15) !important;
    border: 1px solid rgba(255, 255, 255, 0.3) !important;
    border-left: 4px solid #FCB131 !important;
    border-radius: 12px !important;
    color: #ffffff !important;
    backdrop-filter: blur(10px);
    padding: 1rem !important;
}

[data-testid="stSidebar"] .stAlert p {
    color: #ffffff !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
    margin: 0 !important;
}

/* Glass-morphism cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.4);
    border-radius: 20px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    padding: 2.5rem;
    margin-bottom: 2rem;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 0 12px 48px rgba(0, 0, 0, 0.15);
    transform: translateY(-5px);
    border-color: rgba(0, 129, 200, 0.3);
}

/* Olympic-themed stat cards */
.stat-card {
    background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
    border: none;
    border-radius: 16px;
    padding: 2rem;
    text-align: center;
    height: 100%;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.stat-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 4px;
    background: linear-gradient(90deg, #0081C8, #00A3E0, #FCB131, #EE334E, #00A651);
    background-size: 200% 100%;
    animation: olympicShimmer 4s linear infinite;
}

@keyframes olympicShimmer {
    0% { background-position: -100% 0; }
    100% { background-position: 100% 0; }
}

.stat-card:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0 12px 40px rgba(0, 129, 200, 0.2);
}

.stat-value {
    font-size: 3rem;
    font-weight: 800;
    background: linear-gradient(135deg, #0081C8, #00A3E0);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
}

.stat-label {
    font-size: 1.1rem;
    font-weight: 600;
    color: #555;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Modern headers with Olympic theme */
h1, h2, h3 {
    color: #1e3c72;
    font-weight: 800;
    position: relative;
    padding-bottom: 1rem;
}

h1 {
    font-size: 2.5rem;
    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 1.5rem;
}

h1::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100px;
    height: 4px;
    background: linear-gradient(90deg, #0081C8, #FCB131, #EE334E);
    border-radius: 2px;
}

h2 {
    font-size: 1.8rem;
    color: #1e3c72;
}

h3 {
    font-size: 1.4rem;
    color: #2a5298;
}

/* Enhanced tabs with Olympic colors */
[data-testid="stTabs"] button[role="tab"] {
    font-size: 1.05rem;
    font-weight: 600;
    color: #555;
    padding: 1rem 2rem;
    border-radius: 12px 12px 0 0;
    transition: all 0.3s ease;
}

[data-testid="stTabs"] button[role="tab"]:hover {
    color: #0081C8;
    background: rgba(0, 129, 200, 0.05);
}

[data-testid="stTabs"] button[aria-selected="true"] {
    color: #0081C8;
    background: rgba(0, 129, 200, 0.1);
    border-bottom: 3px solid #0081C8;
    font-weight: 700;
}

/* Enhanced buttons */
.stButton > button {
    background: linear-gradient(135deg, #0081C8 0%, #00A3E0 100%);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.75rem 2rem;
    font-weight: 700;
    font-size: 1.1rem;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0, 129, 200, 0.3);
    text-transform: uppercase;
    letter-spacing: 1px;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #006BA6 0%, #0081C8 100%);
    box-shadow: 0 6px 25px rgba(0, 129, 200, 0.5);
    transform: translateY(-2px);
}

/* Enhanced link buttons */
.stLinkButton > a {
    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 0.75rem 1.5rem;
    font-weight: 600;
    text-decoration: none;
    display: inline-block;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(30, 60, 114, 0.3);
}

.stLinkButton > a:hover {
    background: linear-gradient(135deg, #0081C8 0%, #00A3E0 100%);
    box-shadow: 0 6px 25px rgba(0, 129, 200, 0.4);
    transform: translateY(-2px);
}

/* Expander styling */
[data-testid="stExpander"] {
    background: rgba(255, 255, 255, 0.7);
    border: 1px solid rgba(0, 129, 200, 0.2);
    border-radius: 12px;
    margin-bottom: 1rem;
    backdrop-filter: blur(10px);
}

[data-testid="stExpander"] summary {
    font-size: 0 !important;
    font-weight: 700;
    padding: 1rem 1.5rem;
    color: #1e3c72;
}

[data-testid="stExpander"] summary span {
    font-size: 1.1rem !important;
    font-weight: 700 !important;
    color: #1e3c72 !important;
}

[data-testid="stExpander"] summary svg {
    visibility: hidden !important;
    display: none !important;
}

[data-testid="stExpander"] summary::before {
    content: '▶';
    font-size: 1rem !important;
    color: #0081C8;
    transition: transform 0.3s ease;
    display: inline-block;
    margin-right: 0.75rem;
}

[data-testid="stExpander"][aria-expanded="true"] summary::before {
    transform: rotate(90deg);
}

/* Sidebar collapse button */
[data-testid="stSidebarCollapseButton"] {
    color: #ffffff;
    font-size: 0 !important;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 8px;
    transition: all 0.3s ease;
}

[data-testid="stSidebarCollapseButton"]:hover {
    background: rgba(0, 129, 200, 0.3);
}

[data-testid="stSidebarCollapseButton"] svg {
    visibility: hidden !important;
    display: none !important;
}

[data-testid="stSidebarCollapseButton"]::before {
    content: '«';
    font-size: 1.5rem !important;
    font-weight: bold;
    color: #ffffff !important;
}

/* Info boxes */
.stInfo, .stSuccess, .stWarning, .stError {
    border-radius: 12px;
    border: none;
    padding: 1.25rem;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
}

/* Enhanced dataframe */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

/* Select box styling */
.stSelectbox > label {
    font-weight: 600;
    color: #1e3c72;
    margin-bottom: 0.5rem;
}

/* Enhanced footer */
.footer {
    position: relative;
    text-align: center;
    padding: 2rem;
    margin-top: 3rem;
    background: linear-gradient(135deg, rgba(30, 60, 114, 0.05), rgba(42, 82, 152, 0.05));
    border-radius: 16px;
    backdrop-filter: blur(10px);
}

.footer p {
    color: #555;
    font-size: 1rem;
    font-weight: 500;
    margin: 0;
}

.footer a {
    color: #0081C8;
    text-decoration: none;
    font-weight: 700;
    transition: all 0.3s ease;
    position: relative;
}

.footer a::after {
    content: '';
    position: absolute;
    bottom: -2px;
    left: 0;
    width: 0;
    height: 2px;
    background: #0081C8;
    transition: width 0.3s ease;
}

.footer a:hover::after {
    width: 100%;
}

.footer a:hover {
    color: #006BA6;
}

/* Medal colors for charts */
.gold-theme { color: #FFD700 !important; }
.silver-theme { color: #C0C0C0 !important; }
.bronze-theme { color: #CD7F32 !important; }

/* Responsive adjustments */
@media (max-width: 768px) {
    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
    
    h1 {
        font-size: 2rem;
    }
    
    .stat-value {
        font-size: 2rem;
    }
}
</style>
""", unsafe_allow_html=True)

# --- DATA LOADING ---
@st.cache_data
def load_data():
    df = pd.read_csv('athlete_events.csv')
    region_df = pd.read_csv('noc_regions.csv')
    
    df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
    df.dropna(subset=['Year'], inplace=True)
    df['Year'] = df['Year'].astype(int)
    
    return preprocessor.preprocess(df, region_df)

df = load_data()

# --- SIDEBAR ---
with st.sidebar:
    st.image('https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/Olympic_flag.svg/1200px-Olympic_flag.svg.png')
    st.title("🏅 Olympics Analytics")
    
    user_menu = st.radio(
        'Navigate',
        ('🏅 About', 
         '🥇 Medal Tally', 
         '📈 Overall Analysis', 
         '🌍 Country Analysis', 
         '🤸 Athlete Analysis')
    )
    st.markdown("---")
    st.info("📊 Analyzing 120 years of Olympic history from Athens 1896 to Rio 2016 (Note: Analysis done for Summer Olympics Only)")

# --- ABOUT PAGE ---
if user_menu == '🏅 About':
    st.title("🏅 Welcome to Olympic History Dashboard")
    st.markdown("### Explore 120 years of athletic excellence and global competition")
    
    with st.container(border=True):
        st.header("🎯 Project Overview")
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("""
            This comprehensive dashboard provides deep insights into the Summer Olympic Games, spanning over a century of athletic achievement.
            
            **Explore Through Multiple Lenses:**
            - 🥇 **Medal Tally** - Track medals by year and country
            - 📈 **Overall Analysis** - Discover trends and statistics
            - 🌍 **Country Analysis** - Deep dive into national performance
            - 🤸 **Athlete Analysis** - Study demographics and achievements
            
            Navigate using the sidebar to begin your journey through Olympic history!
            """)
        with col2:
            st.markdown("""
            <div class="stat-card">
                <div class="stat-value">120+</div>
                <div class="stat-label">Years of History</div>
            </div>
            """, unsafe_allow_html=True)

    with st.container(border=True):
        st.header("👨‍💻 About the Project")
        st.markdown("""
        This dashboard was developed by **Rahul** as a showcase of data analysis, 
        visualization, and interactive web development expertise.
        
        **Technologies Used:**
        - 🐍 Python & Pandas for data processing
        - 📊 Plotly & Seaborn for visualizations
        - 🎨 Streamlit for interactive UI
        - 📈 Advanced statistical analysis
        """)
        
        st.markdown("### 🔗 Connect & Explore")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.link_button("💻 View Source Code", "https://github.com/RahulDhaka29/Summer_Olympics_Analysis")
        with col2:
            st.link_button("👔 LinkedIn Profile", "https://linkedin.com/in/rahul-yadav-03b41421b")
        with col3:
            st.link_button("📊 Dataset on Kaggle", "https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results")

# --- MEDAL TALLY PAGE ---
elif user_menu == '🥇 Medal Tally':
    st.title("🥇 Olympic Medal Tally")
    st.markdown("### Filter and analyze medal counts by year and country")
    
    with st.container(border=True):
        st.subheader("🔍 Filter Options")
        
        years, country = helper.country_year_list(df)
        
        col1, col2 = st.columns(2)
        with col1:
            selected_year = st.selectbox("📅 Select Year", years)
        with col2:
            selected_country = st.selectbox("🌍 Select Country", country)
    
    with st.container(border=True):
        medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
        
        if selected_year == 'Overall' and selected_country == 'Overall':
            st.header('🌏 Overall Medal Tally')
        elif selected_year != 'Overall' and selected_country == 'Overall':
            st.header(f'🗓️ Medal Tally in {selected_year} Olympics')
        elif selected_year == 'Overall' and selected_country != 'Overall':
            st.header(f'🏆 {selected_country} Overall Performance')
        elif selected_year != 'Overall' and selected_country != 'Overall':
            st.header(f"🏅 {selected_country}'s Performance in {selected_year}")
        
        st.dataframe(medal_tally, use_container_width=True, hide_index=True)

# --- OVERALL ANALYSIS PAGE ---
elif user_menu == '📈 Overall Analysis':
    st.title("📈 Overall Olympics Analysis")
    st.markdown("### Comprehensive statistics and trends across all Olympic Games")
    
    editions = df['Year'].unique().shape[0]
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]

    with st.container(border=True):
        st.header("📊 Key Statistics Dashboard")
        
        cols1 = st.columns(3)
        with cols1[0]:
            st.markdown(f'<div class="stat-card"><div class="stat-value">{editions}</div><div class="stat-label">Olympic Editions</div></div>', unsafe_allow_html=True)
        with cols1[1]:
            st.markdown(f'<div class="stat-card"><div class="stat-value">{cities}</div><div class="stat-label">Host Cities</div></div>', unsafe_allow_html=True)
        with cols1[2]:
            st.markdown(f'<div class="stat-card"><div class="stat-value">{sports}</div><div class="stat-label">Sports Played</div></div>', unsafe_allow_html=True)
        
        st.write("")

        cols2 = st.columns(3)
        with cols2[0]:
            st.markdown(f'<div class="stat-card"><div class="stat-value">{events}</div><div class="stat-label">Total Events</div></div>', unsafe_allow_html=True)
        with cols2[1]:
            st.markdown(f'<div class="stat-card"><div class="stat-value">{nations}</div><div class="stat-label">Participating Nations</div></div>', unsafe_allow_html=True)
        with cols2[2]:
            st.markdown(f'<div class="stat-card"><div class="stat-value">{athletes:,}</div><div class="stat-label">Athletes Competed</div></div>', unsafe_allow_html=True)

    with st.container(border=True):
        st.header("⏳ Participation Trends Over Time")
        st.markdown("Explore how the Olympics have grown across different dimensions")
        
        tab1, tab2, tab3 = st.tabs(["🚩 Nations", "🏃‍♂️ Events", "🤸‍♀️ Athletes"])
        
        with tab1:
            st.markdown("#### Growth in Participating Nations")
            nations_over_time = helper.data_over_time(df, 'region')
            fig_nations = px.line(nations_over_time, x="Edition", y="region", 
                                 template="plotly_white",
                                 labels={"region": "Number of Nations", "Edition": "Olympic Year"})
            fig_nations.update_traces(line_color='#0081C8', line_width=3)
            fig_nations.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_nations, use_container_width=True)
        
        with tab2:
            st.markdown("#### Evolution of Olympic Events")
            events_over_time = helper.data_over_time(df, 'Event')
            fig_events = px.line(events_over_time, x="Edition", y="Event",
                                template="plotly_white",
                                labels={"Event": "Number of Events", "Edition": "Olympic Year"})
            fig_events.update_traces(line_color='#FCB131', line_width=3)
            fig_events.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_events, use_container_width=True)

        with tab3:
            st.markdown("#### Athlete Participation Growth")
            athlete_over_time = helper.data_over_time(df, 'Name')
            fig_athletes = px.line(athlete_over_time, x="Edition", y="Name",
                                  template="plotly_white",
                                  labels={"Name": "Number of Athletes", "Edition": "Olympic Year"})
            fig_athletes.update_traces(line_color='#EE334E', line_width=3)
            fig_athletes.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_athletes, use_container_width=True)
    
    with st.container(border=True):
        st.header("🔥 Event Heatmap: Sports Evolution")
        st.markdown("Track the number of events in each sport across Olympic editions")
        
        heatmap_df = df.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int')
        
        # Display the heatmap directly without expander
        fig, ax = plt.subplots(figsize=(25, 20))
        fig.patch.set_facecolor('white')
        ax.set_facecolor('white')
        
        sns.heatmap(heatmap_df, annot=True, fmt='d', ax=ax, cmap="Blues", linewidths=.5, cbar_kws={'label': 'Number of Events'})
        plt.xlabel("Olympic Year", fontsize=16, fontweight='bold')
        plt.ylabel("Sport", fontsize=16, fontweight='bold')
        plt.tight_layout()
        st.pyplot(fig)

# --- COUNTRY-WISE ANALYSIS PAGE ---
elif user_menu == '🌍 Country Analysis':
    st.title("🌍 Country-wise Performance Analysis")
    st.markdown("### Deep dive into national Olympic achievements")
    
    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()
    
    st.subheader("🔍 Select a Country to Analyze")
    selected_country = st.selectbox('Choose Country', country_list, label_visibility="collapsed")
    
    with st.container(border=True):
        st.header(f"📈 {selected_country}'s Medal Journey")
        country_df = helper.yearwise_medal_tally(df, selected_country)
        fig_country = px.line(country_df, x="Year", y="Medal", template="plotly_white")
        fig_country.update_traces(line_color='#0081C8', line_width=3, fill='tozeroy', fillcolor='rgba(0,129,200,0.1)')
        fig_country.update_layout(
            xaxis_title="Olympic Year", 
            yaxis_title="Total Medals",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig_country, use_container_width=True)

    with st.container(border=True):
        st.header(f"🌟 Top 10 Athletes from {selected_country}")
        top_10_df = helper.most_successful_countrywise(df, selected_country)
        st.dataframe(top_10_df, use_container_width=True, hide_index=True)
        
    with st.container(border=True):
        st.header(f"📊 {selected_country}'s Sport Performance Matrix")
        st.markdown("Medal distribution across sports and years")
        
        pt = helper.country_event_heatmap(df, selected_country)
        
        if pt.empty:
            st.info(f"ℹ️ {selected_country} has not won any medals yet.")
        else:
            # Display the heatmap directly without expander
            fig, ax = plt.subplots(figsize=(20, 15))
            fig.patch.set_facecolor('white')
            ax.set_facecolor('white')
            
            sns.heatmap(pt, annot=True, fmt='d', cmap="YlGnBu", linewidths=.5, cbar_kws={'label': 'Medal Count'})
            plt.xlabel("Olympic Year", fontsize=16, fontweight='bold')
            plt.ylabel("Sport", fontsize=16, fontweight='bold')
            plt.tight_layout()
            st.pyplot(fig)

# --- ATHLETE-WISE ANALYSIS PAGE ---
elif user_menu == '🤸 Athlete Analysis':
    st.title("🤸 Athlete Demographics & Performance")
    st.markdown("### Analyzing the people behind the medals")
    
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])
    
    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()
    
    with st.container(border=True):
        st.header("🎂 Age Distribution by Medal Type")
        st.markdown("Understanding the relationship between age and Olympic success")
        
        fig_age_dist = ff.create_distplot(
            [x1, x2, x3, x4],
            ['Overall Age', '🥇 Gold', '🥈 Silver', '🥉 Bronze'],
            show_hist=False, show_rug=False,
            colors=['#0081C8', '#FFD700', '#C0C0C0', '#CD7F32']
        )
        fig_age_dist.update_layout(
            height=600,
            xaxis_title="Age",
            yaxis_title="Density",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig_age_dist, use_container_width=True)

    with st.container(border=True):
        st.header("🔬 Advanced Athlete Metrics")
        
        tab1, tab2, tab3 = st.tabs(["🥇 Age by Sport", "🏋️ Height vs Weight", "🚻 Gender Trends"])

        with tab1:
            st.subheader("Age Distribution of Gold Medalists by Sport")
            st.markdown("Discover the optimal age for success in different Olympic sports")
            
            famous_sports = ['Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics',
                             'Swimming', 'Badminton', 'Sailing', 'Gymnastics',
                             'Art Competitions', 'Handball', 'Weightlifting', 'Wrestling',
                             'Water Polo', 'Hockey', 'Rowing', 'Fencing',
                             'Shooting', 'Boxing', 'Taekwondo', 'Cycling', 'Diving', 'Canoeing',
                             'Tennis', 'Golf', 'Softball', 'Archery',
                             'Volleyball', 'Synchronized Swimming', 'Table Tennis', 'Baseball',
                             'Rhythmic Gymnastics', 'Rugby Sevens',
                             'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo', 'Ice Hockey']
            
            x_age = []
            name = []
            for sport in famous_sports:
                temp_df = athlete_df[athlete_df['Sport'] == sport]
                gold_ages = temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna()
                if len(gold_ages) > 0:
                    x_age.append(gold_ages)
                    name.append(sport)
            
            if len(x_age) > 0:
                fig_age_sport = ff.create_distplot(x_age, name, show_hist=False, show_rug=False)
                fig_age_sport.update_layout(
                    height=1000,
                    xaxis_title="Age",
                    yaxis_title="Density",
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig_age_sport, use_container_width=True)
            else:
                st.warning("No data available for the selected sports.")
        
        with tab2:
            st.subheader("Physical Attributes Analysis")
            st.markdown("Explore the relationship between height, weight, gender, and medal success")
            
            sport_list = df['Sport'].unique().tolist()
            sport_list.sort()
            sport_list.insert(0, 'Overall')
            
            selected_sport = st.selectbox('🎯 Select a Sport', sport_list)
            
            temp_df = helper.weight_v_height(df, selected_sport)
            fig, ax = plt.subplots(figsize=(12, 10))
            
            fig.patch.set_facecolor('white')
            ax.set_facecolor('white')

            sns.scatterplot(
                x=temp_df['Weight'], 
                y=temp_df['Height'], 
                hue=temp_df['Medal'], 
                style=temp_df['Sex'], 
                s=100, 
                ax=ax, 
                alpha=0.7,
                palette={'Gold': '#FFD700', 'Silver': '#C0C0C0', 'Bronze': '#CD7F32','No Medal':"#217B94"}
            )
            plt.xlabel("Weight (kg)", fontsize=14, fontweight='bold')
            plt.ylabel("Height (cm)", fontsize=14, fontweight='bold')
            plt.title(f"Height vs Weight Distribution - {selected_sport}", fontsize=16, fontweight='bold')
            plt.legend(title='Medal / Gender', bbox_to_anchor=(1.05, 1), loc='upper left')
            plt.tight_layout()
            st.pyplot(fig)

        with tab3:
            st.subheader("Gender Participation Evolution")
            st.markdown("Track the growth of male and female athlete participation over time")
            
            final = helper.men_vs_women(df)
            fig_gender = px.line(
                final, 
                x="Year", 
                y=["Male", "Female"], 
                template="plotly_white",
                labels={"value": "Number of Athletes", "variable": "Gender"}
            )
            fig_gender.update_traces(line_width=3)
            fig_gender.update_layout(
                title="Male vs Female Participation Trends",
                xaxis_title="Olympic Year",
                yaxis_title="Number of Athletes",
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                legend=dict(title="Gender", orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            st.plotly_chart(fig_gender, use_container_width=True)
            
            # Additional insights
            col1, col2 = st.columns(2)
            with col1:
                male_total = final['Male'].sum()
                st.markdown(f'<div class="stat-card"><div class="stat-value">{male_total:,}</div><div class="stat-label">Total Male Athletes</div></div>', unsafe_allow_html=True)
            with col2:
                female_total = final['Female'].sum()
                st.markdown(f'<div class="stat-card"><div class="stat-value">{female_total:,}</div><div class="stat-label">Total Female Athletes</div></div>', unsafe_allow_html=True)

# --- ENHANCED FOOTER ---
st.markdown("---")
st.markdown("""
<div class="footer">
    <p style='font-size: 1.2rem; margin-bottom: 1rem;'>
        <strong>🏅 Built with Passion by Rahul</strong>
    </p>
    <p>
        <a href="https://github.com/RahulDhaka29" target="_blank">🔗 GitHub</a> • 
        <a href="https://www.linkedin.com/in/rahul-dhaka-56b975289/" target="_blank">💼 LinkedIn</a> • 
        <a href="https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results" target="_blank">📊 Dataset</a>
    </p>
    <p style='margin-top: 1rem; font-size: 0.9rem; color: #888;'>
        Powered by Streamlit • Plotly • Pandas • Seaborn
    </p>
    <p style='margin-top: 0.5rem; font-size: 0.85rem; color: #999;'>
        🏅 Celebrating 120+ Years of Olympic Excellence
    </p>
</div>
""", unsafe_allow_html=True)