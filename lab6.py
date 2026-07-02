import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------- Page Config --------------------
st.set_page_config(
    page_title="Sales Performance Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- Custom CSS Styling --------------------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700&display=swap');

    html, body, [class*="css"], [class*="st-"], 
        h1, h2, h3, h4, h5, h6, p, span, label, div {
        font-family: 'Syne', sans-serif !important;
    }

    .main {
        background-color: #white;
    }
    
    .stApp {
        background-color: #black;
    }
    

    .title-container {
        background: linear-gradient(120deg, #0050ab 0%, black 100%);
        padding: 30px 26px;
        border-radius: 14px;
        margin-bottom: 22px;
        box-shadow: 0 4px 14px rgba(43,16,85,0.25);
    }
    .title-container h1 {
        color: white;
        font-size: 34px;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .title-container p {
        color: white;
        font-size: 16px;
        margin: 0;
    }

    div[data-testid="stMetric"] {
        background-color: #3b3939;
        border: 1px solid #e6e6f0;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(43,16,85,0.06);
    }
    div[data-testid="stMetricLabel"] { color: #3b3939; font-weight: 600; }
    div[data-testid="stMetricValue"] { color: white; }

    .section-header {
        background: linear-gradient(120deg, #0050ab 0%, black 100%);
        color: white;
        padding: 10px 16px;
        border-radius: 8px;
        margin-top: 26px;
        margin-bottom: 14px;
        font-size: 20px;
        font-weight: 600;
        box-shadow: 0 2px 8px rgba(43,16,85,0.15);
    }

    .stDownloadButton button {
        background: linear-gradient(120deg, #0050ab 0%, black 100%);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 9px 22px;
        font-weight: 600;
        transition: 0.2s;
    }
    .stDownloadButton button:hover {
        background: linear-gradient(120deg, #3a1670 0%, #0050ab 100%);
        color: white;
        transform: translateY(-1px);
        box-shadow: 0 4px 10px rgba(43,16,85,0.3);
    }

    
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0050ab 0%, #0a0a0a 100%);
    }
    section[data-testid="stSidebar"] * {
        color: #fcfcfc !important;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    section[data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.15);
    }
    /* multiselect tags */
    section[data-testid="stSidebar"] span[data-baseweb="tag"] {
        background-color: #7597de !important;
        color: #fcfcfc !important;
        font-weight: 600;
        border-radius: 6px;
    }
    /* multiselect / select boxes */
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.25) !important;
        border-radius: 8px !important;
    }
    /* slider track & handle */
    section[data-testid="stSidebar"] div[data-baseweb="slider"] div[role="slider"] {
        background-color: #ffffff !important;
        border: 3px solid #7597de !important;
    }
    section[data-testid="stSidebar"] .stSlider [data-baseweb="slider"] > div > div {
        background: #7597de !important;
    }
    /* sidebar info box */
    section[data-testid="stSidebar"] .stMarkdown p {
        color: #fcfcfc !important;
    }

    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# -------------------- Title & Description --------------------
st.markdown("""
    <div class="title-container">
        <h1>📊 Sales Performance Analytics Dashboard</h1>
        <p>Explore employee sales performance across regions and quarters — filter, visualize,
        and download insights on sales revenue and customer satisfaction ratings.</p>
    </div>
""", unsafe_allow_html=True)

# -------------------- Load Data --------------------
@st.cache_data
def load_data():
    df = pd.read_csv("sales_performance.csv")
    return df

df = load_data()

# -------------------- Sidebar Filters --------------------
st.sidebar.markdown("## 🎛️ Filter Options")
st.sidebar.caption("Refine the dataset using the controls below.")
st.sidebar.markdown("---")

st.sidebar.markdown("#### 🌍 Region")
regions = sorted(df["Region"].unique())
selected_region = st.sidebar.multiselect("Select Region(s)", regions, default=regions, label_visibility="collapsed")

st.sidebar.markdown("#### 📅 Quarter")
quarters = sorted(df["Quarter"].unique())
selected_quarter = st.sidebar.multiselect("Select Quarter(s)", quarters, default=quarters, label_visibility="collapsed")

st.sidebar.markdown("#### ⭐ Customer Rating Range")
rating_min, rating_max = float(df["Customer_Rating"].min()), float(df["Customer_Rating"].max())
selected_rating = st.sidebar.slider(
    "Customer Rating Range",
    min_value=rating_min,
    max_value=rating_max,
    value=(rating_min, rating_max),
    step=0.1,
    label_visibility="collapsed"
)

st.sidebar.markdown("#### 💰 Sales Amount Range (₹)")
sales_min, sales_max = int(df["Sales_Amount"].min()), int(df["Sales_Amount"].max())
selected_sales = st.sidebar.slider(
    "Sales Amount Range (₹)",
    min_value=sales_min,
    max_value=sales_max,
    value=(sales_min, sales_max),
    step=1000,
    label_visibility="collapsed"
)

# -------------------- Apply Filters --------------------
filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Quarter"].isin(selected_quarter)) &
    (df["Customer_Rating"].between(selected_rating[0], selected_rating[1])) &
    (df["Sales_Amount"].between(selected_sales[0], selected_sales[1]))
]

st.sidebar.markdown("---")
st.sidebar.markdown(
    f"""
    <div style="background-color:rgba(255,255,255,0.08); padding:12px 14px;
                border-radius:10px; border:1px solid rgba(255,255,255,0.2);">
        <span style="font-size:13px; color:#cfc7ec;">Records matched</span><br>
        <span style="font-size:22px; font-weight:700; color:#ffffff;">{len(filtered_df)} / {len(df)}</span>
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------- Key Metrics --------------------
st.markdown('<div class="section-header">📌 Key Metrics</div>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Employees", len(filtered_df))
col2.metric("Total Sales (₹)", f"{filtered_df['Sales_Amount'].sum():,.0f}" if len(filtered_df) else "0")
col3.metric("Avg Sales (₹)", f"{filtered_df['Sales_Amount'].mean():,.0f}" if len(filtered_df) else "0")
col4.metric("Avg Customer Rating", f"{filtered_df['Customer_Rating'].mean():.2f}" if len(filtered_df) else "0")

# -------------------- Filtered Data Table --------------------
st.markdown('<div class="section-header">📋 Filtered Data</div>', unsafe_allow_html=True)
st.dataframe(filtered_df, use_container_width=True, height=280)

# -------------------- Summary Statistics --------------------
st.markdown('<div class="section-header">📈 Summary Statistics</div>', unsafe_allow_html=True)
if len(filtered_df):
    st.dataframe(filtered_df[["Sales_Amount", "Customer_Rating"]].describe().T, use_container_width=True)
else:
    st.info("No records match the selected filters.")

# -------------------- Visualizations --------------------
st.markdown('<div class="section-header">📊 Visual Insights</div>', unsafe_allow_html=True)

if len(filtered_df) == 0:
    st.warning("No data available to plot. Please adjust your filters.")
else:
    row1_col1, row1_col2 = st.columns(2)

    with row1_col1:
        st.subheader("Average Sales by Region")
        avg_sales_region = filtered_df.groupby("Region", as_index=False)["Sales_Amount"].mean()
        fig_bar = px.bar(
            avg_sales_region,
            x="Region", y="Sales_Amount",
            color="Region",
            text_auto=".2s",
            labels={"Sales_Amount": "Average Sales (₹)"},
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig_bar.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig_bar, use_container_width=True)

    with row1_col2:
        st.subheader("Quarter-wise Distribution")
        quarter_counts = filtered_df["Quarter"].value_counts().reset_index()
        quarter_counts.columns = ["Quarter", "Count"]
        fig_pie = px.pie(
            quarter_counts,
            names="Quarter", values="Count",
            color_discrete_sequence=px.colors.qualitative.Pastel,
            hole=0.4
        )
        fig_pie.update_layout(height=400)
        st.plotly_chart(fig_pie, use_container_width=True)

    row2_col1, row2_col2 = st.columns(2)

    with row2_col1:
        st.subheader("Sales Amount Distribution")
        fig_hist = px.histogram(
            filtered_df,
            x="Sales_Amount",
            nbins=15,
            color_discrete_sequence=["#1f4068"]
        )
        fig_hist.update_layout(
            xaxis_title="Sales Amount (₹)",
            yaxis_title="Number of Employees",
            height=400
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with row2_col2:
        st.subheader("Customer Rating vs Sales Amount")
        fig_scatter = px.scatter(
            filtered_df,
            x="Customer_Rating", y="Sales_Amount",
            color="Region",
            size="Sales_Amount",
            hover_data=["Name", "Quarter"],
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig_scatter.update_layout(height=400)
        st.plotly_chart(fig_scatter, use_container_width=True)

# -------------------- Download Filtered Data --------------------
st.markdown('<div class="section-header">⬇️ Export Data</div>', unsafe_allow_html=True)
csv_data = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_data,
    file_name="filtered_sales_performance.csv",
    mime="text/csv"
)

# -------------------- Footer --------------------
st.markdown("""
    <hr style="margin-top: 40px;">
    <p style="text-align:center; color: gray; font-size: 13px;">
        Sales Performance Analytics Dashboard · Built with Streamlit
    </p>
""", unsafe_allow_html=True)