
import json
import uuid
import io
from contextlib import redirect_stdout

import streamlit as st
from main import run_pipeline


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="MindCare AI | Dashboard",
    page_icon="⚕️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. SESSION STATE
# ==================================================

if "pipeline_result" not in st.session_state:
    st.session_state.pipeline_result = None

if "processing_error" not in st.session_state:
    st.session_state.processing_error = None


# ==================================================
# 3. PROFESSIONAL BLACK & WHITE CSS
# ==================================================

st.markdown("""
<style>

/* GLOBAL BACKGROUND */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #FFFFFF !important;
    color: #222222 !important;
}

.block-container {
    max-width: 1450px;
    padding: 2rem 2.5rem 3rem;
}

/* GENERAL TEXT */

p, label, li {
    color: #333333 !important;
}

h1, h2, h3, h4, h5, h6 {
    color: #111111 !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #F2F2F2 !important;
    border-right: 1px solid #DDDDDD;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #222222 !important;
}

/* SIDEBAR BUTTONS */

[data-testid="stSidebar"] button {
    background: #222222 !important;
    color: #FFFFFF !important;
    border: 1px solid #222222 !important;
}

[data-testid="stSidebar"] button * {
    color: #FFFFFF !important;
}

/* BRAND */

.brand-title {
    font-size: 28px;
    font-weight: 800;
    color: #111111 !important;
}

.brand-subtitle {
    font-size: 13px;
    color: #666666 !important;
}

/* MAIN HEADER */

.main-heading {
    padding: 15px 0 20px;
    border-bottom: 1px solid #DDDDDD;
    margin-bottom: 20px;
}

.main-heading h1 {
    font-size: 34px;
    font-weight: 800;
    color: #111111 !important;
}

.main-heading p {
    color: #666666 !important;
    font-size: 15px;
}

/* SAFETY NOTICE */

.safety-notice {
    background: #F5F5F5 !important;
    border: 1px solid #DDDDDD;
    border-left: 5px solid #444444;
    padding: 18px;
    border-radius: 9px;
    margin: 18px 0 25px;
    color: #333333 !important;
    line-height: 1.8;
}

.safety-notice strong {
    color: #111111 !important;
}

/* SECTION HEADINGS */

.section-heading {
    font-size: 23px;
    font-weight: 750;
    color: #111111 !important;
    margin: 20px 0 12px;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #DDDDDD !important;
    border-radius: 12px !important;
    padding: 20px !important;
    box-shadow: 0 2px 7px rgba(0,0,0,0.04);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #111111 !important;
}

/* INPUT FIELDS */

.stTextArea textarea,
.stTextInput input {
    background: #FFFFFF !important;
    color: #111111 !important;
    border: 1px solid #BBBBBB !important;
    border-radius: 9px !important;
    font-size: 16px !important;
    caret-color: #111111 !important;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #777777 !important;
    opacity: 1 !important;
}

/* BUTTONS */

.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: #222222 !important;
    color: #FFFFFF !important;
    border: 1px solid #222222 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    min-height: 42px;
}

.stButton button *,
.stDownloadButton button *,
.stFormSubmitButton button * {
    color: #FFFFFF !important;
}

.stButton button:hover,
.stDownloadButton button:hover,
.stFormSubmitButton button:hover {
    background: #444444 !important;
    border-color: #444444 !important;
}

/* TABS */

.stTabs [data-baseweb="tab"] {
    color: #333333 !important;
    font-weight: 600;
}

.stTabs [data-baseweb="tab"] * {
    color: #333333 !important;
}

.stTabs [aria-selected="true"],
.stTabs [aria-selected="true"] * {
    color: #111111 !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #DDDDDD !important;
    border-radius: 9px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: #222222 !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 9px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #222222 !important;
}

/* CODE BLOCKS - WHITE TEXT ON DARK BACKGROUND */

[data-testid="stCodeBlock"] {
    background: #222222 !important;
    border-radius: 8px !important;
}

[data-testid="stCodeBlock"] pre,
[data-testid="stCodeBlock"] code,
[data-testid="stCodeBlock"] pre span {
    background: #222222 !important;
    color: #FFFFFF !important;
}

/* JSON VIEW */

[data-testid="stJson"] {
    background: #222222 !important;
    color: #FFFFFF !important;
    padding: 12px;
    border-radius: 8px;
}

[data-testid="stJson"] pre,
[data-testid="stJson"] code,
[data-testid="stJson"] span {
    color: #FFFFFF !important;
}

/* STATUS CARDS */

.status-card {
    background: #FFFFFF !important;
    border: 1px solid #DDDDDD;
    border-radius: 11px;
    padding: 20px;
    min-height: 145px;
    box-shadow: 0 2px 7px rgba(0,0,0,0.04);
}

.status-title {
    font-size: 12px;
    font-weight: 700;
    color: #777777 !important;
    letter-spacing: 1px;
}

.status-value {
    font-size: 19px;
    font-weight: 750;
    color: #111111 !important;
    margin: 12px 0 5px;
}

.status-card p {
    color: #666666 !important;
    font-size: 13px;
}

/* DIVIDERS */

hr {
    border-color: #DDDDDD !important;
}

/* FOOTER */

.footer {
    text-align: center;
    border-top: 1px solid #DDDDDD;
    padding-top: 20px;
    margin-top: 35px;
    color: #777777 !important;
    font-size: 12px;
    /* Risk Status Visibility Fix */

.stAlert {
    color: #000000 !important;
    background-color: #F2F2F2 !important;
    border: 1px solid #CCCCCC !important;
}

.stAlert p,
.stAlert div,
.stAlert span {
    color: #000000 !important;
}

/* Error / Warning / Success messages */
[data-testid="stAlert"] * {
    color: #000000 !important;
}

/* HIGH Risk */
.high-risk {
    background-color: #FCE8E8 !important;
    color: #B00020 !important;
    padding: 15px;
    border: 1px solid #B00020;
    border-radius: 8px;
    font-weight: bold;
}

/* MODERATE Risk */
.moderate-risk {
    background-color: #FFF3CD !important;
    color: #795500 !important;
    padding: 15px;
    border: 1px solid #D6A300;
    border-radius: 8px;
    font-weight: bold;
}

/* LOW Risk */
.low-risk {
    background-color: #E8F5E9 !important;
    color: #1B5E20 !important;
    padding: 15px;
    border: 1px solid #388E3C;
    border-radius: 8px;
    font-weight: bold;

}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown(
        '<div class="brand-title">MindCare AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">Wellness Support Dashboard</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.divider()

    st.markdown("### Navigation")

    st.markdown("""
    - Dashboard Overview
    - Message Analysis
    - Risk Assessment
    - SOP Information
    - Escalation Monitoring
    - Audit Records
    """)

    st.divider()

    st.markdown("### Project Information")

    st.caption(
        "An educational demonstration of an AI-powered "
        "mental wellness support workflow."
    )

    st.write("**Technology Stack**")
    st.caption("Python")
    st.caption("Streamlit")
    st.caption("Scikit-learn")
    st.caption("Groq API")

    st.divider()

    st.caption("Application Version: 1.0.0")
    st.caption("Educational Demonstration")


# ==================================================
# 5. MAIN HEADER
# ==================================================

st.markdown("""
<div class="main-heading">
    <h1>MindCare AI Dashboard</h1>
    <p>
        Mental Wellness Crisis Response SOP Pipeline
        | AI-powered message analysis and support workflow
    </p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# 6. SAFETY NOTICE
# ==================================================

st.markdown("""
<div class="safety-notice">
    <strong>Educational Demonstration Only</strong><br>
    This system demonstrates automated message analysis,
    SOP retrieval and support response workflows.
    Its keyword-based risk classification may be inaccurate.
    It does not provide clinical diagnosis, determine whether
    a person is safe, contact emergency services or replace
    qualified human support.
</div>
""", unsafe_allow_html=True)


# ==================================================
# 7. MESSAGE ANALYSIS FORM
# ==================================================

st.markdown(
    '<div class="section-heading">Message Analysis</div>',
    unsafe_allow_html=True
)

st.write(
    "Enter a sample message to run it through the "
    "mental wellness support pipeline."
)

with st.form("message_analysis_form"):

    user_message = st.text_area(
        "Enter Message",
        placeholder=(
            "Example: I am feeling overwhelmed "
            "and need some support..."
        ),
        height=140,
        max_chars=5000
    )

    submitted = st.form_submit_button(
        "Analyze Message",
        use_container_width=True
    )


# ==================================================
# 8. RUN PIPELINE
# ==================================================

if submitted:

    if not user_message.strip():

        st.warning("Please enter a message before analysis.")

    else:

        scenario_data = {
            "scenario_id": (
                f"WEB-{uuid.uuid4().hex[:8].upper()}"
            ),
            "message": user_message.strip(),
            "source": "streamlit_dashboard"
        }

        try:

            with st.spinner(
                "Processing message through the AI pipeline..."
            ):

                captured_output = io.StringIO()

                with redirect_stdout(captured_output):

                    result = run_pipeline(
                        scenario_data=scenario_data
                    )

            if not isinstance(result, dict):
                raise ValueError(
                    "Unexpected response received from backend."
                )

            if "error" in result:

                st.session_state.pipeline_result = None
                st.session_state.processing_error = str(
                    result["error"]
                )

            else:

                st.session_state.pipeline_result = result
                st.session_state.processing_error = None

        except Exception as error:

            st.session_state.pipeline_result = None
            st.session_state.processing_error = str(error)


# ==================================================
# 9. PROCESSING ERROR
# ==================================================

if st.session_state.processing_error:

    st.error(
        "Unable to process the message. "
        "Please check the backend and try again."
    )

    with st.expander("View Technical Error"):
        st.code(st.session_state.processing_error)


# ==================================================
# 10. DISPLAY RESULTS
# ==================================================

result = st.session_state.pipeline_result


if result:

    risk_data = result.get("risk_assessment", {})
    escalation = result.get("escalation", {})
    audit = result.get("audit_record", {})

    risk = risk_data.get("risk_level", "UNKNOWN")

    sop_results = result.get("retrieved_sops", [])

    if not isinstance(sop_results, list):
        sop_results = []

    # ----------------------------------------------
    # OVERVIEW METRICS
    # ----------------------------------------------

    st.divider()

    st.markdown(
        '<div class="section-heading">Analysis Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Risk Classification", risk)

    with col2:
        st.metric(
            "Human Review Flag",
            "Required" if risk_data.get(
                "requires_human_review", False
            ) else "Not Flagged"
        )

    with col3:
        st.metric("SOP Matches", len(sop_results))

    with col4:
        st.metric(
            "Escalation Status",
            escalation.get(
                "escalation_status",
                "N/A"
            )
        )

    # ----------------------------------------------
    # RISK STATUS
    # ----------------------------------------------

    st.markdown("### Risk Status")

    if risk == "HIGH":

        st.error(
            "**HIGH RISK FLAG** — Human review is required. "
            "Follow the organization's approved human-support "
            "and emergency procedures. This application does "
            "not contact a responder."
        )

    elif risk == "MODERATE":

        st.warning(
            "**MODERATE RISK FLAG** — Distress-related keywords "
            "were detected. This classification is limited "
            "and does not establish safety."
        )

    else:

        st.info(
            "**LOW RISK FLAG** — No configured risk keywords "
            "were detected. This does not establish safety."
        )

    # ----------------------------------------------
    # RESULT TABS
    # ----------------------------------------------

    st.divider()

    st.markdown(
        '<div class="section-heading">Detailed Analysis</div>',
        unsafe_allow_html=True
    )

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Risk Assessment",
        "SOP Information",
        "AI Responses",
        "Escalation",
        "Audit Record"
    ])

    # ==============================================
    # TAB 1 - RISK ASSESSMENT
    # ==============================================

    with tab1:

        st.subheader("Risk Assessment Details")

        st.write(
            "**Scenario ID:**",
            result.get("scenario", {}).get(
                "scenario_id", "N/A"
            )
        )

        st.write("**Risk Level:**", risk)

        st.write(
            "**Reason:**",
            risk_data.get("reason", "Not available")
        )

        st.write(
            "**Human Review Required:**",
            risk_data.get(
                "requires_human_review",
                False
            )
        )

        st.divider()

        st.caption(
            "This classification is based on configured "
            "keywords and is not a clinical assessment."
        )

    # ==============================================
    # TAB 2 - SOP INFORMATION
    # ==============================================

    with tab2:

        st.subheader("Retrieved SOP Information")

        if sop_results:

            for index, sop in enumerate(
                sop_results,
                start=1
            ):

                with st.expander(
                    f"SOP Result {index}",
                    expanded=(index == 1)
                ):

                    if isinstance(sop, dict):
                        st.json(sop)
                    else:
                        st.write(sop)

        else:

            st.info(
                "No matching SOP information was retrieved "
                "for this message."
            )

        st.caption(
            "The SOP content is demonstration material, "
            "not an official clinical procedure."
        )

    # ==============================================
    # TAB 3 - AI RESPONSES
    # ==============================================

    with tab3:

        st.subheader("Support Response")

        st.markdown("**Predefined Support Response**")

        support_response = result.get(
            "support_response",
            "Not available"
        )

        if isinstance(support_response, dict):
            st.json(support_response)
        else:
            st.write(support_response)

        st.divider()

        st.markdown("**AI Provider Response**")

        provider_response = result.get(
            "provider_response",
            "Not available"
        )

        if isinstance(provider_response, dict):
            st.json(provider_response)
        else:
            st.write(provider_response)

        st.caption(
            "AI-generated content is not a substitute "
            "for trained human support."
        )

    # ==============================================
    # TAB 4 - ESCALATION
    # ==============================================

    with tab4:

        st.subheader("Escalation Monitoring")

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                "**Escalation Required:**",
                escalation.get(
                    "escalation_required",
                    False
                )
            )

            st.write(
                "**Escalation Status:**",
                escalation.get(
                    "escalation_status",
                    "N/A"
                )
            )

        with col2:

            st.write(
                "**Priority:**",
                escalation.get(
                    "priority",
                    "N/A"
                )
            )

            st.write(
                "**Timestamp:**",
                escalation.get(
                    "timestamp",
                    "N/A"
                )
            )

        st.divider()

        st.markdown("**Recommended Action**")

        st.write(
            escalation.get(
                "action",
                "No action information available."
            )
        )

        st.warning(
            "This application creates a local escalation record "
            "only. It does not send alerts or contact a human responder."
        )

    # ==============================================
    # TAB 5 - AUDIT RECORD
    # ==============================================

    with tab5:

        st.subheader("Audit Record")

        if audit:

            st.json(audit)

        else:

            st.info(
                "No audit record is available in the response."
            )

        st.caption(
            "Audit information is intended for demonstration "
            "and application traceability."
        )

    # ----------------------------------------------
    # DOWNLOAD REPORT
    # ----------------------------------------------

    st.divider()

    st.markdown("### Export Analysis Report")

    report_json = json.dumps(
        result,
        indent=4,
        ensure_ascii=False
    )

    scenario_id = result.get(
        "scenario", {}
    ).get("scenario_id", "report")

    col1, col2 = st.columns([2, 1])

    with col1:

        st.download_button(
            label="Download JSON Report",
            data=report_json,
            file_name=f"mindcare_report_{scenario_id}.json",
            mime="application/json",
            use_container_width=True
        )

    with col2:

        if st.button(
            "Clear Results",
            use_container_width=True
        ):

            st.session_state.pipeline_result = None
            st.session_state.processing_error = None
            st.rerun()


# ==================================================
# 11. EMPTY DASHBOARD STATE
# ==================================================

else:

    if not st.session_state.processing_error:

        st.divider()

        st.markdown(
            '<div class="section-heading">Dashboard Overview</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown(
                '<div class="status-card">'
                '<div class="status-title">MODULE 01</div>'
                '<div class="status-value">Message Analysis</div>'
                '<p>Process sample messages.</p>'
                '</div>',
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                '<div class="status-card">'
                '<div class="status-title">MODULE 02</div>'
                '<div class="status-value">SOP Retrieval</div>'
                '<p>Retrieve relevant demo SOP content.</p>'
                '</div>',
                unsafe_allow_html=True
            )

        with col3:

            st.markdown(
                '<div class="status-card">'
                '<div class="status-title">MODULE 03</div>'
                '<div class="status-value">Audit & Escalation</div>'
                '<p>Track local workflow records.</p>'
                '</div>',
                unsafe_allow_html=True
            )

        st.info(
            "Enter a sample message in the Message Analysis "
            "section above to view the pipeline results."
        )


# ==================================================
# 12. FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    <strong>MindCare AI</strong><br>
    Mental Wellness Crisis Response SOP Pipeline<br>
    Educational Demonstration · Version 1.0.0
</div>
""", unsafe_allow_html=True)




