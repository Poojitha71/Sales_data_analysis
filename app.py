
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Sales Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM LIGHT THEME
# =====================================================

st.markdown("""
<style>

/* Application background */
.stApp {
    background-color: #F4F7FB;
    color: #243247;
}

/* Main content spacing */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5EAF1;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #334155 !important;
}

/* Headings */
h1, h2, h3 {
    color: #17365D !important;
    font-weight: 700 !important;
}

/* Main text */
.stApp p {
    color: #475569;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E3EAF2;
    border-radius: 14px;
    padding: 20px 18px;
    box-shadow: 0 3px 12px rgba(30, 50, 80, 0.05);
    min-height: 115px;
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-size: 14px !important;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #17365D !important;
    font-size: 27px !important;
    font-weight: 700 !important;
}

/* Sidebar title */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #17365D !important;
}

/* Select boxes and multiselect */
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border-color: #CBD5E1 !important;
}

/* Input fields */
[data-testid="stDateInput"] input {
    background-color: #FFFFFF;
    color: #243247 !important;
}

/* Radio labels */
[data-testid="stRadio"] label {
    color: #334155 !important;
}

/* Download button */
.stDownloadButton button {
    background-color: #0F766E;
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background-color: #115E59;
    color: white !important;
}

/* Regular buttons */
.stButton button {
    border-radius: 8px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #E2E8F0;
}

/* Caption */
[data-testid="stCaptionContainer"] {
    color: #64748B !important;
}

/* Section spacing */
section[data-testid="stVerticalBlock"] {
    gap: 1rem;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. COLOR CONFIGURATION
# =====================================================

NAVY = "#17365D"
TEAL = "#0F9D91"
BLUE = "#3984D6"
ORANGE = "#F59E0B"
PURPLE = "#8B5CF6"
GREEN = "#16A36A"

CHART_TEMPLATE = "plotly_white"


# =====================================================
# 4. COMMON CHART STYLING FUNCTION
# =====================================================

def style_chart(fig, height=400):

    fig.update_layout(
        template=CHART_TEMPLATE,
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            size=12,
            color="#334155"
        ),
        title_font=dict(
            size=19,
            color=NAVY
        ),
        margin=dict(
            l=35,
            r=25,
            t=65,
            b=45
        ),
        legend=dict(
            bgcolor="rgba(255,255,255,0)",
            font=dict(color="#475569")
        ),
        hoverlabel=dict(
            bgcolor="#17365D",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        color="#475569",
        linecolor="#E2E8F0"
    )

    fig.update_yaxes(
        gridcolor="#EDF1F5",
        color="#475569",
        zerolinecolor="#E2E8F0"
    )

    return fig


# =====================================================
# 5. LOAD DATASET
# =====================================================

@st.cache_data
def load_data():

    file_path = (
        Path(__file__).parent
        / "dataset"
        / "sales_data.csv"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    data = pd.read_csv(file_path)

    required_columns = [
        "Order_ID",
        "Order_Date",
        "Product",
        "Category",
        "Region",
        "Quantity",
        "Unit_Price",
        "Unit_Cost",
        "Customer",
        "Payment_Mode"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    data["Order_Date"] = pd.to_datetime(
        data["Order_Date"],
        errors="coerce"
    )

    data["Revenue"] = (
        data["Quantity"] * data["Unit_Price"]
    )

    data["Profit"] = (
        data["Quantity"]
        * (data["Unit_Price"] - data["Unit_Cost"])
    )

    data["Profit_Margin"] = (
        data["Profit"] / data["Revenue"] * 100
    )

    data["Month"] = (
        data["Order_Date"].dt.to_period("M").astype(str)
    )

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()


# =====================================================
# 6. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.markdown(
    f"""
    <div style="
        padding: 15px 5px;
        border-bottom: 1px solid #E5EAF1;
        margin-bottom: 20px;
    ">
        <div style="font-size: 27px;">📊</div>
        <h2 style="
            color: {NAVY};
            margin: 5px 0;
            font-size: 23px;
        ">Sales Intelligence</h2>
        <p style="
            color: #64748B;
            font-size: 12px;
            margin: 0;
        ">BUSINESS ANALYTICS PLATFORM</p>
    </div>
    """,
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Sales Trends",
        "Product Analysis",
        "Regional Analysis",
        "Customer Insights",
        "Data Explorer"
    ]
)


# =====================================================
# 7. SIDEBAR FILTERS
# =====================================================

st.sidebar.markdown("---")
st.sidebar.subheader("🔎 Filters")

min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

selected_regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

selected_categories = st.sidebar.multiselect(
    "Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

selected_products = st.sidebar.multiselect(
    "Product",
    options=sorted(df["Product"].dropna().unique()),
    default=sorted(df["Product"].dropna().unique())
)

selected_payments = st.sidebar.multiselect(
    "Payment Mode",
    options=sorted(df["Payment_Mode"].dropna().unique()),
    default=sorted(df["Payment_Mode"].dropna().unique())
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "Sales Intelligence Dashboard | Version 1.0"
)


# =====================================================
# 8. FILTER DATA
# =====================================================

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

    start_date, end_date = date_range

    filtered_df = df[
        (df["Order_Date"].dt.date >= start_date)
        & (df["Order_Date"].dt.date <= end_date)
    ].copy()

else:
    filtered_df = df.copy()

filtered_df = filtered_df[
    filtered_df["Region"].isin(selected_regions)
    & filtered_df["Category"].isin(selected_categories)
    & filtered_df["Product"].isin(selected_products)
    & filtered_df["Payment_Mode"].isin(selected_payments)
].copy()


# =====================================================
# 9. DASHBOARD HEADER
# =====================================================

st.title("Sales Performance Dashboard")

st.markdown(
    """
    <p style="
        color: #64748B;
        font-size: 15px;
        margin-top: -10px;
    ">
    Monitor business performance, analyze sales trends,
    and discover valuable business insights.
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")


# =====================================================
# 10. KPI CALCULATIONS
# =====================================================

total_revenue = filtered_df["Revenue"].sum()

total_profit = filtered_df["Profit"].sum()

total_orders = filtered_df["Order_ID"].nunique()

total_quantity = filtered_df["Quantity"].sum()

total_customers = filtered_df["Customer"].nunique()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)


# =====================================================
# 11. KPI CARDS
# =====================================================

st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "Units Sold",
    f"{total_quantity:,}"
)

col5, col6, col7 = st.columns(3)

col5.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

col6.metric(
    "Average Order Value",
    f"₹{average_order_value:,.2f}"
)

col7.metric(
    "Unique Customers",
    f"{total_customers:,}"
)

st.markdown("---")


# =====================================================
# 12. EMPTY DATA HANDLING
# =====================================================

if filtered_df.empty:

    st.warning(
        "No records found. Please adjust your dashboard filters."
    )

    st.stop()


# =====================================================
# 13. OVERVIEW PAGE
# =====================================================

if page == "Overview":

    st.subheader("Business Performance Overview")

    left, right = st.columns(2)

    # Monthly revenue and profit

    monthly = filtered_df.groupby("Month").agg(
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum")
    ).reset_index().sort_values("Month")

    with left:

        fig = px.line(
            monthly,
            x="Month",
            y=["Revenue", "Profit"],
            markers=True,
            title="Monthly Revenue & Profit",
            color_discrete_sequence=[BLUE, TEAL]
        )

        fig.update_traces(
            line=dict(width=3)
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Category revenue

    category = filtered_df.groupby(
        "Category"
    )["Revenue"].sum().reset_index()

    with right:

        fig = px.pie(
            category,
            names="Category",
            values="Revenue",
            hole=0.58,
            title="Revenue Contribution by Category",
            color_discrete_sequence=[
                BLUE, TEAL, ORANGE, PURPLE
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Product revenue

    st.subheader("Top Performing Products")

    product = filtered_df.groupby(
        "Product"
    )["Revenue"].sum().reset_index().sort_values(
        "Revenue",
        ascending=False
    )

    fig = px.bar(
        product,
        x="Product",
        y="Revenue",
        color="Revenue",
        text_auto=".2s",
        title="Product Revenue Comparison",
        color_continuous_scale="Teal"
    )

    fig.update_traces(
        textposition="outside"
    )

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =====================================================
# 14. SALES TRENDS PAGE
# =====================================================

elif page == "Sales Trends":

    st.subheader("📈 Sales Trend Analysis")

    monthly = filtered_df.groupby("Month").agg(
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "nunique"),
        Quantity=("Quantity", "sum")
    ).reset_index().sort_values("Month")

    # Revenue chart

    fig = px.bar(
        monthly,
        x="Month",
        y="Revenue",
        color="Revenue",
        text_auto=".2s",
        title="Monthly Revenue Trend",
        color_continuous_scale="Teal"
    )

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Profit chart

    fig = px.line(
        monthly,
        x="Month",
        y="Profit",
        markers=True,
        title="Monthly Profit Trend",
        color_discrete_sequence=[TEAL]
    )

    fig.update_traces(
        line=dict(width=3)
    )

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Monthly table

    st.subheader("Monthly Performance Details")

    st.dataframe(
        monthly,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 15. PRODUCT ANALYSIS PAGE
# =====================================================

elif page == "Product Analysis":

    st.subheader("📦 Product Performance Analysis")

    product = filtered_df.groupby("Product").agg(
        Quantity=("Quantity", "sum"),
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum")
    ).reset_index().sort_values(
        "Revenue",
        ascending=False
    )

    left, right = st.columns(2)

    # Revenue by product

    with left:

        fig = px.bar(
            product,
            x="Product",
            y="Revenue",
            color="Revenue",
            title="Revenue by Product",
            color_continuous_scale="Blues"
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Quantity by product

    with right:

        fig = px.bar(
            product,
            x="Product",
            y="Quantity",
            color="Quantity",
            title="Quantity Sold by Product",
            color_continuous_scale="Teal"
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Revenue versus profit

    st.subheader("Product Revenue vs Profit")

    fig = px.scatter(
        product,
        x="Revenue",
        y="Profit",
        size="Quantity",
        color="Product",
        hover_name="Product",
        title="Product Profitability Comparison"
    )

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Product Performance Details")

    st.dataframe(
        product,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 16. REGIONAL ANALYSIS PAGE
# =====================================================

elif page == "Regional Analysis":

    st.subheader("🌍 Regional Sales Performance")

    region = filtered_df.groupby("Region").agg(
        Orders=("Order_ID", "nunique"),
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    ).reset_index().sort_values(
        "Revenue",
        ascending=False
    )

    left, right = st.columns(2)

    # Regional revenue

    with left:

        fig = px.bar(
            region,
            x="Region",
            y="Revenue",
            color="Region",
            title="Revenue by Region",
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Regional profit

    with right:

        fig = px.bar(
            region,
            x="Region",
            y="Profit",
            color="Region",
            title="Profit by Region",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Regional table

    st.subheader("Regional Performance Details")

    st.dataframe(
        region,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 17. CUSTOMER INSIGHTS PAGE
# =====================================================

elif page == "Customer Insights":

    st.subheader("👥 Customer Behaviour Analysis")

    customer = filtered_df.groupby("Customer").agg(
        Orders=("Order_ID", "nunique"),
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum")
    ).reset_index().sort_values(
        "Revenue",
        ascending=False
    )

    payment = filtered_df.groupby(
        "Payment_Mode"
    ).agg(
        Orders=("Order_ID", "nunique"),
        Revenue=("Revenue", "sum")
    ).reset_index()

    left, right = st.columns(2)

    # Customer revenue

    with left:

        fig = px.bar(
            customer,
            x="Customer",
            y="Revenue",
            color="Revenue",
            title="Revenue by Customer",
            color_continuous_scale="Blues"
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Payment mode analysis

    with right:

        fig = px.pie(
            payment,
            names="Payment_Mode",
            values="Orders",
            hole=0.55,
            title="Orders by Payment Mode",
            color_discrete_sequence=[
                BLUE, TEAL, ORANGE, PURPLE
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig = style_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Customer details

    st.subheader("Customer Performance Details")

    st.dataframe(
        customer,
        use_container_width=True,
        hide_index=True
    )

    # Payment details

    st.subheader("Payment Mode Details")

    st.dataframe(
        payment,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 18. DATA EXPLORER PAGE
# =====================================================

elif page == "Data Explorer":

    st.subheader("🔍 Sales Data Explorer")

    st.markdown(
        "Explore, inspect and download your filtered sales records."
    )

    search = st.text_input(
        "Search by Order ID, Product or Customer",
        placeholder="Example: ORD001, Laptop, Rahul"
    )

    display_df = filtered_df.copy()

    if search:

        search_mask = (
            display_df["Order_ID"].astype(str).str.contains(
                search, case=False, na=False
            )
            | display_df["Product"].astype(str).str.contains(
                search, case=False, na=False
            )
            | display_df["Customer"].astype(str).str.contains(
                search, case=False, na=False
            )
        )

        display_df = display_df[search_mask]

    st.caption(
        f"Displaying {len(display_df)} records"
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = display_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered CSV",
        data=csv_data,
        file_name="sales_analysis_export.csv",
        mime="text/csv"
    )


# =====================================================
# 19. FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align: center;
        padding: 15px;
        color: #64748B;
        font-size: 13px;
    ">
        <b style="color: #17365D;">
            Sales Intelligence Dashboard
        </b>
        <br>
        Built with Python | Pandas | Streamlit | Plotly
        <br>
        Sales Data Analysis Project
    </div>
    """,
    unsafe_allow_html=True
)
