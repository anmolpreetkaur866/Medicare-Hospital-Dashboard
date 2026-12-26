
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Medicare Hospital Dashboard",
    page_icon="🏥",
    layout="wide"
)

# ==========================================
# 2. DESIGN / CSS
# ==========================================

st.markdown("""
<style>

/* ==========================================
   MEDICARE - PREMIUM DASHBOARD THEME
========================================== */

.stApp {
    background: #F3F6FB;
    color: #243B53;
    font-family: "Segoe UI", sans-serif;
}

/* Main headings */
h1, h2, h3 {
    color: #17365D;
    font-weight: 700;
    letter-spacing: -0.4px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #102B4E;
    border-right: 1px solid #25466D;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

[data-testid="stSidebar"] h1 {
    font-size: 29px;
    font-weight: 800;
}

[data-testid="stSidebar"] hr {
    border-color: #355477;
}

/* Sidebar navigation */
div[role="radiogroup"] {
    gap: 9px;
}

div[role="radiogroup"] label {
    background: #1B3B60;
    border: 1px solid #355477;
    border-radius: 11px;
    padding: 11px 13px;
    transition: all 0.2s ease;
}

div[role="radiogroup"] label:hover {
    background: #2B527B;
    border-color: #60A5FA;
}

div[role="radiogroup"] label[data-checked="true"] {
    background: #3B82B8;
    border-color: #60A5FA;
    color: white;
}

/* KPI Cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #E0E8F2;
    box-shadow: 0 4px 14px rgba(23, 54, 93, 0.07);
    transition: all 0.2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #60A5FA;
    box-shadow: 0 7px 20px rgba(23, 54, 93, 0.12);
}

[data-testid="stMetricLabel"] {
    color: #64748B;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #17365D;
    font-weight: 800;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 9px;
    background: #E7EDF6;
    padding: 7px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: #FFFFFF;
    border-radius: 9px;
    padding: 10px 17px;
    color: #17365D;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: #17365D !important;
    color: #FFFFFF !important;
}

/* Charts */
[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border-radius: 15px;
    padding: 10px;
    border: 1px solid #E0E8F2;
    box-shadow: 0 3px 12px rgba(23, 54, 93, 0.05);
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #DCE5F0;
    border-radius: 12px;
}

/* Input fields */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Dividers */
hr {
    border-color: #DCE5F0;
}

/* Buttons */
.stButton button {
    background: #17365D;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

.stButton button:hover {
    background: #2563A6;
    color: white;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv("Hospital_Master_Dataset.csv")
    patients_df = pd.read_csv("Cleaned_Patients.csv")
    return df, patients_df

df, patients_df = load_data()


# ==========================================
# 4. PREPARE DATA
# ==========================================

df["Total_Bill"] = pd.to_numeric(df["Total_Bill"], errors="coerce")

patients_df["Age"] = pd.to_numeric(
    patients_df["Age"], errors="coerce"
)

if "Admission_Date" in df.columns:
    df["Admission_Date"] = pd.to_datetime(
        df["Admission_Date"], errors="coerce"
    )

if "Hospital_Stay" in df.columns:
    df["Hospital_Stay"] = pd.to_numeric(
        df["Hospital_Stay"], errors="coerce"
    )


# ==========================================
# 5. CHART FUNCTIONS
# ==========================================

CHART_TEMPLATE = "plotly_white"


def bar_chart(data, title, horizontal=False):

    data = data.dropna()

    if data.empty:
        st.info("No data available.")
        return

    chart_data = data.reset_index()
    chart_data.columns = ["Category", "Value"]

    if horizontal:
        fig = px.bar(
            chart_data,
            x="Value",
            y="Category",
            orientation="h",
            title=title,
            text="Value",
            template="plotly_white",
            color="Value",
            color_continuous_scale=["#BFDFFF", "#3B82B8", "#17365D"]
        )
    else:
        fig = px.bar(
            chart_data,
            x="Category",
            y="Value",
            title=title,
            text="Value",
            template="plotly_white",
            color="Value",
            color_continuous_scale=["#BFDFFF", "#3B82B8", "#17365D"]
        )

    fig.update_traces(
        textposition="outside",
        textfont=dict(size=12, color="#17365D"),
        marker_line_width=0,
        hovertemplate="<b>%{x}</b><br>Value: %{y}<extra></extra>"
    )

    fig.update_layout(
        height=400,
        margin=dict(l=25, r=25, t=65, b=40),
        showlegend=False,
        title=dict(
            font=dict(size=19, color="#17365D"),
            x=0.02
        ),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="Arial",
            color="#334155",
            size=12
        ),
        coloraxis_showscale=False,
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(showgrid=True, gridcolor="#EAF0F7", zeroline=False)
    )

    st.plotly_chart(fig, use_container_width=True)


def pie_chart(data, title, hole=0):

    data = data.dropna()

    if data.empty:
        st.info("No data available.")
        return

    chart_data = data.reset_index()
    chart_data.columns = ["Category", "Value"]

    fig = px.pie(
        chart_data,
        names="Category",
        values="Value",
        hole=hole,
        title=title,
        template=CHART_TEMPLATE
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig.update_layout(
        height=400,
        margin=dict(l=15, r=15, t=60, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)


def line_chart(data, title, y_title="Value"):

    data = data.dropna()

    if data.empty:
        st.info("No data available.")
        return

    chart_data = data.reset_index()
    chart_data.columns = ["Period", "Value"]

    fig = px.line(
        chart_data,
        x="Period",
        y="Value",
        title=title,
        markers=True,
        template=CHART_TEMPLATE
    )

    fig.update_traces(
        line=dict(color="#2563A6", width=3),
        marker=dict(size=7)
    )

    fig.update_layout(
        height=390,
        yaxis_title=y_title,
        margin=dict(l=20, r=20, t=60, b=30)
    )

    st.plotly_chart(fig, use_container_width=True)


def area_chart(data, title):

    data = data.dropna()

    if data.empty:
        st.info("No data available.")
        return

    chart_data = data.reset_index()
    chart_data.columns = ["Period", "Value"]

    fig = px.area(
        chart_data,
        x="Period",
        y="Value",
        title=title,
        template=CHART_TEMPLATE
    )

    fig.update_traces(
        line_color="#2563A6",
        fillcolor="rgba(59,130,184,0.25)"
    )

    fig.update_layout(
        height=390,
        margin=dict(l=20, r=20, t=60, b=30)
    )

    st.plotly_chart(fig, use_container_width=True)


def histogram_chart(data, title, x_title):

    data = pd.to_numeric(data, errors="coerce").dropna()

    if data.empty:
        st.info("No data available.")
        return

    fig = px.histogram(
        data,
        x=data,
        nbins=20,
        title=title,
        template=CHART_TEMPLATE
    )

    fig.update_traces(
        marker_color="#3B82B8",
        marker_line_color="white",
        marker_line_width=1
    )

    fig.update_layout(
        height=380,
        xaxis_title=x_title,
        yaxis_title="Number of Records",
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)


def scatter_chart(data, x, y, title):

    plot_data = data[[x, y]].copy()

    plot_data[x] = pd.to_numeric(plot_data[x], errors="coerce")
    plot_data[y] = pd.to_numeric(plot_data[y], errors="coerce")
    plot_data = plot_data.dropna()

    if plot_data.empty:
        st.info("No data available.")
        return

    fig = px.scatter(
        plot_data,
        x=x,
        y=y,
        title=title,
        opacity=0.65,
        template=CHART_TEMPLATE
    )

    fig.update_traces(marker_color="#2563A6")

    fig.update_layout(height=400)

    st.plotly_chart(fig, use_container_width=True)



def metric_row(items):

    cols = st.columns(len(items), gap="medium")

    for col, (label, value) in zip(cols, items):

        with col:
            with st.container(border=True):
                st.metric(
                    label=label,
                    value=value,
                    border=False
                )


def quick_tabs(names):

    return st.tabs(names)


def show_table(data, title):

    st.subheader(title)

    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 6. DATA PREPARATION FOR PAGES
# ==========================================

doctors = df.drop_duplicates("Doctor_ID").copy()
diseases = df.drop_duplicates("Disease_ID").copy()
admissions = df.drop_duplicates("Admission_ID").copy()
billing = df.drop_duplicates("Admission_ID").copy()

total_revenue = billing["Total_Bill"].sum()
average_bill = billing["Total_Bill"].mean()


# ==========================================
# 7. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🏥 Medicare")
st.sidebar.caption("Hospital Management System")
st.sidebar.divider()

menu = st.sidebar.radio(
    "MAIN MENU",
    [
        "🏠  Home",
        "🩺  Patients",
        "👨‍⚕️  Doctors",
        "🦠  Diseases",
        "🏥  Admissions",
        "💳  Billing",
        "📊  Analytics"
    ],
    key="main_menu"
)

st.sidebar.divider()
st.sidebar.caption("Hospital Data Analytics")
st.sidebar.caption("Python • MySQL • Streamlit")


# ==========================================
# 8. HOME PAGE
# ==========================================

if menu == "🏠  Home":

        st.markdown("""
    <div style="
        background: linear-gradient(120deg, #102B4E 0%, #1F5685 60%, #3B82B8 100%);
        padding: 28px 32px;
        border-radius: 18px;
        margin-bottom: 22px;
        box-shadow: 0 8px 24px rgba(16,43,78,0.16);
    ">
        <div style="color:#BFDFFF; font-size:13px; font-weight:700;
                    letter-spacing:1.4px;">
            MEDICARE • HEALTHCARE INTELLIGENCE
        </div>
        <div style="color:#FFFFFF; font-size:30px; font-weight:800;
                    margin-top:8px;">
            Hospital Performance Overview
        </div>
        <div style="color:#E5F1FF; font-size:15px; margin-top:7px;">
            Monitor patients, admissions, departments and hospital revenue in one place.
        </div>
    </div>
    """, unsafe_allow_html=True)

    metric_row([
        ("👥 Total Patients", f"{patients_df['Patient_ID'].nunique():,}"),
        ("👨‍⚕️ Total Doctors", f"{doctors['Doctor_ID'].nunique():,}"),
        ("🏥 Total Admissions", f"{len(admissions):,}"),
        ("🦠 Total Diseases", f"{diseases['Disease_ID'].nunique():,}")
    ])

    st.write("")

    metric_row([
        ("💰 Total Revenue", f"₹{total_revenue:,.2f}"),
        ("🧾 Average Bill", f"₹{average_bill:,.2f}")
    ])

    st.divider()

    tab1, tab2, tab3, tab4 = quick_tabs([
        "Overview",
        "Patients",
        "Revenue",
        "Admissions"
    ])

    with tab1:

        st.subheader("Hospital Overview")

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                df["Admission_Status"].value_counts(),
                "Admission Status",
                hole=0.45
            )

        with c2:
            pie_chart(
                df["Payment_Mode"].value_counts(),
                "Payment Mode Distribution"
            )

    with tab2:

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                patients_df["Gender"].value_counts(),
                "Gender Distribution",
                hole=0.45
            )

        with c2:
            histogram_chart(
                patients_df["Age"],
                "Patient Age Distribution",
                "Age"
            )

    with tab3:

        st.metric("Total Revenue", f"₹{total_revenue:,.2f}")

        revenue_mode = billing.groupby("Payment_Mode")["Total_Bill"].sum()

        bar_chart(
            revenue_mode,
            "Revenue by Payment Mode"
        )

    with tab4:

        monthly = (
            admissions.dropna(subset=["Admission_Date"])
            .assign(Month=lambda x: x["Admission_Date"].dt.to_period("M").astype(str))
            .groupby("Month")["Admission_ID"]
            .nunique()
        )

        line_chart(monthly, "Monthly Admissions Trend")


# ==========================================
# 9. PATIENTS PAGE
# ==========================================

elif menu == "🩺  Patients":

    st.title("🩺 Patient Directory")
    st.caption("Patient Records & Demographic Analysis")
    st.divider()

    tab1, tab2, tab3, tab4, tab5 = quick_tabs([
        "Overview",
        "Gender",
        "Age",
        "Blood Group",
        "Records"
    ])

    with tab1:

        metric_row([
            ("Total Patients", f"{patients_df['Patient_ID'].nunique():,}"),
            ("Average Age", f"{patients_df['Age'].mean():.1f} years"),
            ("Total Cities", f"{patients_df['City'].nunique():,}")
        ])

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                patients_df["Gender"].value_counts(),
                "Gender Distribution",
                hole=0.45
            )

        with c2:
            bar_chart(
                patients_df["City"].value_counts().head(10),
                "Top 10 Cities",
                horizontal=True
            )

    with tab2:

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                patients_df["Gender"].value_counts(),
                "Patient Gender Distribution"
            )

        with c2:
            bar_chart(
                patients_df["Gender"].value_counts(),
                "Gender-wise Patient Count"
            )

    with tab3:

        histogram_chart(
            patients_df["Age"],
            "Patient Age Distribution",
            "Age"
        )

        age_groups = pd.cut(
            patients_df["Age"],
            bins=[0, 18, 30, 45, 60, 100],
            labels=["0-18", "19-30", "31-45", "46-60", "60+"]
        )

        pie_chart(
            age_groups.value_counts().sort_index(),
            "Age Group Distribution",
            hole=0.4
        )

    with tab4:

        pie_chart(
            patients_df["Blood_Group"].value_counts(),
            "Blood Group Distribution",
            hole=0.45
        )

        bar_chart(
            patients_df["Blood_Group"].value_counts(),
            "Blood Group Count"
        )

    with tab5:

        search = st.text_input("Search Patient Name or ID")

        patient_view = patients_df.copy()

        if search:
            patient_view = patient_view[
                patient_view["Patient_Name"].astype(str).str.contains(
                    search, case=False, na=False
                )
                |
                patient_view["Patient_ID"].astype(str).str.contains(
                    search, case=False, na=False
                )
            ]

        st.metric("Displayed Patients", len(patient_view))

        show_table(patient_view, "Patient Records")


# ==========================================
# 10. DOCTORS PAGE
# ==========================================

elif menu == "👨‍⚕️  Doctors":

    st.title("👨‍⚕️ Doctors Management")
    st.caption("Doctor Details & Department Analysis")
    st.divider()

    tab1, tab2, tab3, tab4 = quick_tabs([
        "Overview",
        "Departments",
        "Experience",
        "Records"
    ])

    with tab1:

        metric_row([
            ("Total Doctors", f"{len(doctors):,}"),
            ("Departments", f"{doctors['Department'].nunique():,}"),
            ("Average Experience", f"{doctors['Experience'].mean():.1f} years")
        ])

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                doctors["Department"].value_counts(),
                "Department Distribution",
                hole=0.45
            )

        with c2:
            bar_chart(
                doctors["Department"].value_counts(),
                "Doctors by Department",
                horizontal=True
            )

    with tab2:

        pie_chart(
            doctors["Department"].value_counts(),
            "Department Share"
        )

        bar_chart(
            doctors["Department"].value_counts(),
            "Department-wise Doctors"
        )

    with tab3:

        histogram_chart(
            doctors["Experience"],
            "Doctor Experience Distribution",
            "Years of Experience"
        )

        scatter_chart(
            doctors,
            "Experience",
            "Consultation_Fee",
            "Experience vs Consultation Fee"
        )

    with tab4:

        doctor_columns = [
            "Doctor_ID", "Doctor_Name", "Department",
            "Qualification", "Experience", "Consultation_Fee",
            "Joining_Date", "Shift", "Room_Number", "Status"
        ]

        available = [c for c in doctor_columns if c in doctors.columns]

        show_table(doctors[available], "Doctor Records")


# ==========================================
# 11. DISEASES PAGE
# ==========================================

elif menu == "🦠  Diseases":

    st.title("🦠 Diseases Analysis")
    st.caption("Disease Categories, Severity & Risk")
    st.divider()

    tab1, tab2, tab3, tab4 = quick_tabs([
        "Overview",
        "Categories",
        "Risk & Severity",
        "Records"
    ])

    with tab1:

        metric_row([
            ("Total Diseases", f"{len(diseases):,}"),
            ("Categories", f"{diseases['Category'].nunique():,}"),
            ("Risk Levels", f"{diseases['Risk_Level'].nunique():,}")
        ])

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                diseases["Category"].value_counts(),
                "Disease Categories",
                hole=0.4
            )

        with c2:
            bar_chart(
                diseases["Severity_Level"].value_counts(),
                "Severity Level"
            )

    with tab2:

        pie_chart(
            diseases["Category"].value_counts(),
            "Disease Category Distribution"
        )

        bar_chart(
            diseases["Category"].value_counts(),
            "Disease Count by Category",
            horizontal=True
        )

    with tab3:

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                diseases["Risk_Level"].value_counts(),
                "Disease Risk Level",
                hole=0.4
            )

        with c2:
            pie_chart(
                diseases["Severity_Level"].value_counts(),
                "Disease Severity"
            )

        histogram_chart(
            diseases["Recovery_Days"],
            "Recovery Days Distribution",
            "Recovery Days"
        )

    with tab4:

        disease_columns = [
            "Disease_ID", "Disease_Name", "Category",
            "Severity_Level", "Symptoms", "Treatment_Type",
            "Disease_type", "Recovery_Days", "Risk_Level"
        ]

        available = [c for c in disease_columns if c in diseases.columns]

        show_table(diseases[available], "Disease Records")


# ==========================================
# 12. ADMISSIONS PAGE
# ==========================================

elif menu == "🏥  Admissions":

    st.title("🏥 Hospital Admissions")
    st.caption("Admission Records & Hospital Stay Analysis")
    st.divider()

    tab1, tab2, tab3, tab4, tab5 = quick_tabs([
        "Overview",
        "Status",
        "Monthly Trend",
        "Ward Analysis",
        "Records"
    ])

    with tab1:

        active = admissions["Admission_Status"].astype(str).str.lower().str.contains(
            "admitted|active", na=False
        ).sum()

        metric_row([
            ("Total Admissions", f"{len(admissions):,}"),
            ("Currently Admitted", f"{active:,}"),
            ("Average Stay", f"{admissions['Hospital_Stay'].mean():.1f} days")
        ])

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                admissions["Admission_Status"].value_counts(),
                "Admission Status",
                hole=0.45
            )

        with c2:
            pie_chart(
                admissions["Ward_Type"].value_counts(),
                "Ward Distribution"
            )

    with tab2:

        pie_chart(
            admissions["Admission_Status"].value_counts(),
            "Admission Status Distribution",
            hole=0.4
        )

        bar_chart(
            admissions["Admission_Status"].value_counts(),
            "Admission Status Count"
        )

    with tab3:

        monthly = (
            admissions.dropna(subset=["Admission_Date"])
            .assign(Month=lambda x: x["Admission_Date"].dt.to_period("M").astype(str))
            .groupby("Month")["Admission_ID"]
            .nunique()
        )

        line_chart(monthly, "Monthly Admissions Trend")

        area_chart(monthly, "Monthly Admissions Area Chart")

    with tab4:

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                admissions["Ward_Type"].value_counts(),
                "Ward Distribution"
            )

        with c2:
            bar_chart(
                admissions["Ward_Type"].value_counts(),
                "Admissions by Ward",
                horizontal=True
            )

        histogram_chart(
            admissions["Hospital_Stay"],
            "Hospital Stay Distribution",
            "Days"
        )

    with tab5:

        show_table(admissions, "Admission Records")


# ==========================================
# 13. BILLING PAGE
# ==========================================

elif menu == "💳  Billing":

    st.title("💳 Hospital Billing")
    st.caption("Revenue, Payment & Cost Analysis")
    st.divider()

    tab1, tab2, tab3, tab4, tab5 = quick_tabs([
        "Overview",
        "Revenue",
        "Payment Mode",
        "Payment Status",
        "Records"
    ])

    with tab1:

        metric_row([
            ("Total Revenue", f"₹{total_revenue:,.2f}"),
            ("Average Bill", f"₹{average_bill:,.2f}"),
            ("Total Bills", f"{len(billing):,}")
        ])

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                billing["Payment_Mode"].value_counts(),
                "Payment Mode",
                hole=0.45
            )

        with c2:
            pie_chart(
                billing["Payment_Status"].value_counts(),
                "Payment Status",
                hole=0.45
            )

    with tab2:

        revenue_mode = billing.groupby("Payment_Mode")["Total_Bill"].sum()

        bar_chart(
            revenue_mode,
            "Revenue by Payment Mode"
        )

        pie_chart(
            revenue_mode,
            "Revenue Share by Payment Mode",
            hole=0.45
        )

    with tab3:

        pie_chart(
            billing["Payment_Mode"].value_counts(),
            "Payment Mode Distribution"
        )

        bar_chart(
            billing["Payment_Mode"].value_counts(),
            "Payment Mode Count",
            horizontal=True
        )

    with tab4:

        pie_chart(
            billing["Payment_Status"].value_counts(),
            "Payment Status Distribution",
            hole=0.45
        )

        bar_chart(
            billing["Payment_Status"].value_counts(),
            "Payment Status Count"
        )

    with tab5:

        show_table(billing, "Billing Records")


# ==========================================
# 14. ANALYTICS PAGE
# ==========================================

elif menu == "📊  Analytics":

    st.title("📊 Hospital Analytics")
    st.caption("Business Intelligence & Performance Insights")
    st.divider()

    tab1, tab2, tab3, tab4, tab5 = quick_tabs([
        "Revenue",
        "Payments",
        "Patients",
        "Admissions",
        "Filters"
    ])

    with tab1:

        metric_row([
            ("Total Revenue", f"₹{total_revenue:,.2f}"),
            ("Average Bill", f"₹{average_bill:,.2f}")
        ])

        revenue_mode = billing.groupby("Payment_Mode")["Total_Bill"].sum()

        c1, c2 = st.columns(2)

        with c1:
            bar_chart(
                revenue_mode,
                "Revenue by Payment Mode"
            )

        with c2:
            pie_chart(
                revenue_mode,
                "Revenue Share",
                hole=0.45
            )

        scatter_chart(
            billing,
            "Admission_ID",
            "Total_Bill",
            "Admission ID vs Total Bill"
        )

    with tab2:

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                df["Payment_Status"].value_counts(),
                "Payment Status"
            )

        with c2:
            pie_chart(
                df["Payment_Mode"].value_counts(),
                "Payment Mode",
                hole=0.45
            )

    with tab3:

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                patients_df["Gender"].value_counts(),
                "Gender Distribution"
            )

        with c2:
            histogram_chart(
                patients_df["Age"],
                "Patient Age Distribution",
                "Age"
            )

        bar_chart(
            patients_df["City"].value_counts().head(15),
            "Top 15 Cities",
            horizontal=True
        )

    with tab4:

        status = admissions["Admission_Status"].value_counts()

        c1, c2 = st.columns(2)

        with c1:
            pie_chart(
                status,
                "Admission Status"
            )

        with c2:
            pie_chart(
                admissions["Ward_Type"].value_counts(),
                "Ward Distribution",
                hole=0.4
            )

        monthly = (
            admissions.dropna(subset=["Admission_Date"])
            .assign(Month=lambda x: x["Admission_Date"].dt.to_period("M").astype(str))
            .groupby("Month")["Admission_ID"]
            .nunique()
        )

        line_chart(monthly, "Monthly Admissions")

        monthly_revenue = (
            billing.assign(
                Month=pd.to_datetime(
                    billing["Admission_ID"].map(
                        df.drop_duplicates("Admission_ID")
                        .set_index("Admission_ID")["Admission_Date"]
                    ),
                    errors="coerce"
                ).dt.to_period("M").astype(str)
            )
            .groupby("Month")["Total_Bill"]
            .sum()
        )

        monthly_revenue = monthly_revenue[
            monthly_revenue.index != "NaT"
        ]

        area_chart(monthly_revenue, "Monthly Revenue Trend")

    with tab5:

        st.subheader("Patient Data Filters")

        gender_options = ["All"] + sorted(
            patients_df["Gender"].dropna().unique().tolist()
        )

        selected_gender = st.selectbox(
            "Select Gender",
            gender_options
        )

        min_age = int(patients_df["Age"].min())
        max_age = int(patients_df["Age"].max())

        age_range = st.slider(
            "Select Age Range",
            min_age,
            max_age,
            (min_age, max_age)
        )

        patient_data = patients_df.copy()

        if selected_gender != "All":
            patient_data = patient_data[
                patient_data["Gender"] == selected_gender
            ]

        patient_data = patient_data[
            patient_data["Age"].between(
                age_range[0], age_range[1]
            )
        ]

        st.metric(
            "Filtered Patients",
            f"{patient_data['Patient_ID'].nunique():,}"
        )

        show_table(
            patient_data[
                ["Patient_ID", "Patient_Name", "Gender", "Age"]
            ],
            "Filtered Patient Records"
        )

        st.divider()

        st.subheader("Billing Filters")

        mode_options = ["All"] + sorted(
            df["Payment_Mode"].dropna().unique().tolist()
        )

        status_options = ["All"] + sorted(
            df["Payment_Status"].dropna().unique().tolist()
        )

        selected_mode = st.selectbox(
            "Payment Mode",
            mode_options
        )

        selected_status = st.selectbox(
            "Payment Status",
            status_options
        )

        billing_data = billing.copy()

        if selected_mode != "All":
            billing_data = billing_data[
                billing_data["Payment_Mode"] == selected_mode
            ]

        if selected_status != "All":
            billing_data = billing_data[
                billing_data["Payment_Status"] == selected_status
            ]

        metric_row([
            ("Filtered Bills", f"{len(billing_data):,}"),
            ("Filtered Revenue", f"₹{billing_data['Total_Bill'].sum():,.2f}")
        ])

        show_table(
            billing_data[
                ["Admission_ID", "Total_Bill", "Payment_Mode", "Payment_Status"]
            ],
            "Filtered Billing Records"
        )


# ==========================================
# 15. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center style='color:#718096;'>"
    "Medicare Hospital Analytics Dashboard | Built with Python & Streamlit"
    "</center>",
    unsafe_allow_html=True
)
