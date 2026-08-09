import streamlit as st
import pandas as pd

from models.complaint import Complaint
from services.ai_service import AIService
from database.database_manager import DatabaseManager
from services.complaint_manager import ComplaintManager
from services.analytics_service import AnalyticsService


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="CivicIQ - AI Smart Civic Services",
    page_icon="🏙️",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.title {
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    font-size: 18px;
    color: #666;
}

.card {
    padding: 20px;
    border-radius: 12px;
    background-color: white;
    border: 1px solid #ddd;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# INITIALIZE SYSTEM
# ============================================================

@st.cache_resource
def initialize_system():

    database = DatabaseManager()

    ai_service = AIService()

    complaint_manager = ComplaintManager(
        database,
        ai_service
    )

    analytics = AnalyticsService(
        database
    )

    return (
        database,
        ai_service,
        complaint_manager,
        analytics
    )


database, ai_service, complaint_manager, analytics = initialize_system()


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="title">🏙️ CivicIQ</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI Smart Civic Services — Batch 4 Statistics Project'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Citizen Portal",
        "Admin Dashboard",
        "AI Testing",
        "About"
    ]
)


# ============================================================
# CITIZEN PORTAL
# ============================================================

if page == "Citizen Portal":

    st.header("📢 Report a Civic Problem")

    st.write(
        "Describe your local problem. "
        "Our AI will classify the complaint and estimate its priority."
    )

    description = st.text_area(
        "Complaint Description",
        placeholder=(
            "Example: There is a large water leak near the main road "
            "and traffic is becoming difficult."
        ),
        height=150
    )

    location = st.text_input(
        "Location",
        placeholder="Example: Latifabad Unit 7, Hyderabad"
    )

    citizen_name = st.text_input(
        "Citizen Name (Optional)"
    )

    citizen_contact = st.text_input(
        "Contact (Optional)"
    )

    if st.button(
        "🤖 Analyze & Submit Complaint",
        type="primary"
    ):

        if description.strip() == "":
            st.error("Please enter a complaint.")

        elif location.strip() == "":
            st.error("Please enter the location.")

        else:

            with st.spinner(
                "AI is analyzing your complaint..."
            ):

                complaint = complaint_manager.create_complaint(
                    description=description,
                    location=location,
                    citizen_name=citizen_name,
                    citizen_contact=citizen_contact
                )

            st.success(
                f"Complaint submitted successfully! "
                f"Complaint ID: {complaint.complaint_id}"
            )

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Category",
                complaint.category
            )

            col2.metric(
                "Priority",
                complaint.priority
            )

            col3.metric(
                "Department",
                complaint.assigned_department
            )

            col4.metric(
                "Status",
                complaint.status
            )

            st.subheader("🤖 AI Analysis")

            st.info(
                complaint.ai_summary
            )

            st.write(
                f"AI Confidence: "
                f"{complaint.ai_confidence:.2%}"
            )


# ============================================================
# ADMIN DASHBOARD
# ============================================================

elif page == "Admin Dashboard":

    st.header("📊 Statistical Admin Dashboard")

    dataframe = analytics.get_dataframe()

    if dataframe.empty:

        st.warning(
            "No complaints available yet."
        )

        st.info(
            "Go to Citizen Portal and submit some complaints first."
        )

    else:

        # ----------------------------------------------------
        # BASIC METRICS
        # ----------------------------------------------------

        metrics = analytics.get_metrics()

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric(
            "Total Complaints",
            metrics["total"]
        )

        col2.metric(
            "Open",
            metrics["open"]
        )

        col3.metric(
            "Urgent",
            metrics["urgent"]
        )

        col4.metric(
            "Resolved",
            metrics["resolved"]
        )

        col5.metric(
            "Avg Resolution",
            f'{metrics["average_resolution"]:.2f} hours'
        )

        st.divider()


        # ----------------------------------------------------
        # FILTERS
        # ----------------------------------------------------

        st.subheader("🔎 Search & Filters")

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            search = st.text_input(
                "Search"
            )

        with col2:

            categories = [
                "All"
            ] + sorted(
                dataframe["category"].unique()
            )

            selected_category = st.selectbox(
                "Category",
                categories
            )

        with col3:

            priorities = [
                "All"
            ] + sorted(
                dataframe["priority"].unique()
            )

            selected_priority = st.selectbox(
                "Priority",
                priorities
            )

        with col4:

            statuses = [
                "All"
            ] + sorted(
                dataframe["status"].unique()
            )

            selected_status = st.selectbox(
                "Status",
                statuses
            )


        filtered = analytics.filter_data(
            dataframe,
            search,
            selected_category,
            selected_priority,
            selected_status
        )


        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )


        # ----------------------------------------------------
        # CHARTS
        # ----------------------------------------------------

        st.subheader("📈 Complaint Statistics")

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                "Complaints by Category"
            )

            category_data = analytics.category_counts()

            st.bar_chart(
                category_data
            )

        with col2:

            st.write(
                "Priority Distribution"
            )

            priority_data = analytics.priority_counts()

            st.bar_chart(
                priority_data
            )


        col1, col2 = st.columns(2)

        with col1:

            st.write(
                "Complaints by Status"
            )

            status_data = analytics.status_counts()

            st.bar_chart(
                status_data
            )

        with col2:

            st.write(
                "Complaints by Department"
            )

            department_data = analytics.department_counts()

            st.bar_chart(
                department_data
            )


        # ----------------------------------------------------
        # STATISTICS
        # ----------------------------------------------------

        st.subheader(
            "📐 Descriptive Statistics"
        )

        statistics = analytics.descriptive_statistics()

        stats_dataframe = pd.DataFrame(
            {
                "Statistic": statistics.keys(),
                "Value": statistics.values()
            }
        )

        st.dataframe(
            stats_dataframe,
            use_container_width=True,
            hide_index=True
        )


        # ----------------------------------------------------
        # STATISTICAL INTERPRETATION
        # ----------------------------------------------------

        st.subheader(
            "💡 Statistical Interpretation"
        )

        insights = analytics.generate_insights()

        for insight in insights:

            st.write(
                "• " + insight
            )


# ============================================================
# AI TESTING
# ============================================================

elif page == "AI Testing":

    st.header("🤖 AI Model Testing")

    st.write(
        "Enter a new complaint and test the AI model."
    )

    text = st.text_area(
        "Complaint",
        "The road has a huge pothole and motorcycles are falling."
    )

    if st.button(
        "Run AI Analysis",
        type="primary"
    ):

        if text.strip() == "":

            st.warning(
                "Please enter a complaint."
            )

        else:

            result = ai_service.analyze(
                text
            )

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Category",
                result["category"]
            )

            col2.metric(
                "Priority",
                result["priority"]
            )

            col3.metric(
                "Confidence",
                f'{result["confidence"]:.2%}'
            )

            col4.metric(
                "Department",
                result["department"]
            )

            st.success(
                result["summary"]
            )

            st.subheader(
                "AI Model"
            )

            st.write(
                "Category Model:"
            )

            st.code(
                "TF-IDF + Logistic Regression"
            )

            st.write(
                "Priority Model:"
            )

            st.code(
                "TF-IDF + Logistic Regression"
            )


# ============================================================
# ABOUT
# ============================================================

elif page == "About":

    st.header("ℹ️ About CivicIQ")

    st.write(
        """
        CivicIQ is an AI-powered civic complaint management
        system developed for the AI & Data Science Batch 4
        Statistics benchmark.

        The system allows citizens to report local problems.

        Artificial Intelligence is then used to:

        • Classify complaints
        • Predict priority
        • Recommend department
        • Generate an operational summary

        Statistics are used to understand:

        • Complaint frequencies
        • Category distribution
        • Priority distribution
        • Resolution times
        • Mean
        • Median
        • Mode
        • Variance
        • Standard deviation
        • Quartiles
        • IQR
        • Outliers
        """
    )