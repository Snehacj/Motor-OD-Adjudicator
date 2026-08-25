import os
import tempfile
import streamlit as st

from app.claim.pdf_claim_processor import PDFClaimProcessor
from app.pipeline.claim_pipeline import ClaimPipeline
from app.tools.schemas import ClaimLineItem


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Motor OD Adjudicator",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background: #0b0f17;
    }

    #MainMenu, footer {
        visibility: hidden;
    }

    section[data-testid="stSidebar"] {
        background: #151923;
        border-right: 1px solid #263247;
    }

    .hero {
        background: linear-gradient(135deg, #111827, #172033, #111827);
        border: 1px solid #263247;
        border-radius: 24px;
        padding: 34px 40px;
        margin-bottom: 24px;
    }

    .hero-title {
        font-size: 40px;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        font-size: 18px;
        color: #aeb9cc;
        margin-bottom: 8px;
    }

    .hero-description {
        font-size: 15px;
        color: #8f9bad;
        line-height: 1.6;
    }

    .section-title {
        font-size: 25px;
        font-weight: 750;
        color: #f4f7fb;
        margin: 25px 0 14px;
    }

    .metric-card {
        background: #111827;
        border: 1px solid #263247;
        border-radius: 16px;
        padding: 18px;
        min-height: 105px;
    }

    .metric-label {
        color: #8f9bad;
        font-size: 13px;
        margin-bottom: 7px;
    }

    .metric-value {
        color: #ffffff;
        font-size: 25px;
        font-weight: 750;
    }

    .risk-low, .risk-medium, .risk-high {
        border-radius: 16px;
        padding: 20px;
        text-align: center;
    }

    .risk-low {
        background: #123522;
        border: 1px solid #1f8b55;
    }

    .risk-medium {
        background: #403712;
        border: 1px solid #b69a22;
    }

    .risk-high {
        background: #401719;
        border: 1px solid #b83a3a;
    }

    .risk-score {
        font-size: 36px;
        font-weight: 800;
        color: #ffffff;
    }

    .risk-label {
        font-size: 17px;
        font-weight: 700;
        color: #ffffff;
    }

    .decision {
        border-radius: 16px;
        padding: 22px;
        font-size: 24px;
        font-weight: 800;
        text-align: center;
        margin: 12px 0 20px;
    }

    .decision-human {
        background: #403b12;
        border: 1px solid #a99b2b;
        color: #fff0a6;
    }

    .decision-approve {
        background: #123522;
        border: 1px solid #1f8b55;
        color: #8affbf;
    }

    .decision-reject {
        background: #401719;
        border: 1px solid #b83a3a;
        color: #ff9c9c;
    }

    .status-box {
        background: #111827;
        border: 1px solid #263247;
        border-radius: 14px;
        padding: 16px;
    }

    .stButton > button {
        width: 100%;
        border-radius: 11px;
        min-height: 46px;
        font-weight: 700;
    }

    .sidebar-title {
        color: #ffffff;
        font-size: 21px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .small-muted {
        color: #8f9bad;
        font-size: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HELPERS
# ============================================================

def get_value(obj, key, default=None):
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def money(value):
    return f"₹{float(value):,.2f}"


def risk_class(level):
    level = str(level).upper()
    if level == "HIGH":
        return "risk-high"
    if level == "MEDIUM":
        return "risk-medium"
    return "risk-low"


def decision_class(decision):
    decision = str(decision).upper()
    if decision == "APPROVE":
        return "decision-approve"
    if decision == "REJECT":
        return "decision-reject"
    return "decision-human"


def section_title(title):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# SESSION STATE
# ============================================================

if "result" not in st.session_state:
    st.session_state["result"] = None

if "claim" not in st.session_state:
    st.session_state["claim"] = None

if "privacy" not in st.session_state:
    st.session_state["privacy"] = None

if "filename" not in st.session_state:
    st.session_state["filename"] = None


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:
    st.markdown(
        '<div class="sidebar-title">🚗 Motor OD</div>',
        unsafe_allow_html=True,
    )
    st.success("● Backend Ready")

    st.markdown("### Navigation")

    pages = [
        "🏠 Dashboard",
        "📄 Claim Details",
        "🧮 Assessment",
        "🛡️ Fraud & Risk",
        "🤖 AI Adjudication",
        "🔒 Privacy & Audit",
    ]

    selected_page = st.radio(
        "Go to",
        pages,
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown("### Processing Pipeline")
    pipeline_modules = [
        "📄 PDF Processing",
        "🔐 PII Redaction",
        "📋 Claim Extraction",
        "📚 RAG Calculation",
        "🛡️ Fraud Detection",
        "🛡️ Decision Guardrail",
        "🤖 AI Adjudication",
        "📝 Audit Logging",
    ]

    for module in pipeline_modules:
        st.markdown(f"✓ {module}")

    st.divider()

    st.markdown(
        '<div class="small-muted">'
        "AI-assisted Motor Own Damage Claim Assessment"
        "</div>",
        unsafe_allow_html=True,
    )


# ============================================================
# HERO
# ============================================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-title">🚗 Motor OD Adjudicator</div>
        <div class="hero-subtitle">
            AI-assisted Motor Own Damage Claim Assessment
        </div>
        <div class="hero-description">
            Upload a garage estimate PDF and run claim extraction,
            deterministic RAG calculation, fraud assessment,
            decision guardrails and explainable AI adjudication.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# UPLOAD / MANUAL VERIFICATION
# ============================================================

section_title("📤 Upload Claim Document")

uploaded_file = st.file_uploader(
    "Upload a Motor OD garage estimate / claim PDF",
    type=["pdf"],
    help="Upload the claim document in PDF format.",
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")
else:
    st.info("Upload a claim PDF, or use the manual fields below to verify claim information.")

section_title("✏️ Claim Details")

st.caption(
    "PDF extraction is the default. You can enter values below to manually "
    "verify or override the extracted claim information."
)

m1, m2, m3 = st.columns(3)

manual_claim_id = m1.text_input(
    "Claim ID",
    placeholder="e.g. CLM-WEB-001",
)

manual_age = m2.text_input(
    "Vehicle Age (years)",
    placeholder="e.g. 3.33",
)

manual_engine = m3.text_input(
    "Engine Capacity (cc)",
    placeholder="e.g. 1197",
)

m4, m5, m6 = st.columns(3)

manual_ncb = m4.text_input(
    "NCB (%)",
    placeholder="e.g. 35",
)

manual_policy = m5.text_input(
    "Policy Type",
    placeholder="e.g. Comprehensive Private Car Package Policy",
)

manual_zero_dep = m6.selectbox(
    "Zero Depreciation",
    ["Use extracted value", "Active", "Not Active"],
)

manual_description = st.text_area(
    "Accident Description",
    placeholder="e.g. Front bumper and fender damaged in an accident...",
    height=90,
)

if st.button("🚀 PROCESS CLAIM", type="primary"):
    if not uploaded_file:
        st.warning("Please upload a claim PDF first. Manual fields can be used to verify or override extracted values.")
    else:
        temp_path = None

        try:
            with st.spinner("Processing claim..."):
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf",
                ) as temp_file:
                    temp_file.write(uploaded_file.getbuffer())
                    temp_path = temp_file.name

                processor = PDFClaimProcessor()

                processed = processor.process(
                    file_path=temp_path,
                    claim_id="CLM-WEB-001",
                )

                claim = processed["claim"]
                privacy = processed["privacy"]

                vehicle = get_value(claim, "vehicle", {})
                policy = get_value(claim, "policy", {})
                line_items = get_value(claim, "line_items", [])

                pipeline_items = [
                    ClaimLineItem(
                        part_name=get_value(item, "part_name", ""),
                        category=get_value(item, "category", ""),
                        claimed_amount=float(
                            get_value(item, "claimed_amount", 0)
                        ),
                    )
                    for item in line_items
                ]

                pipeline = ClaimPipeline()

                extracted_claim_id = get_value(
                    claim, "claim_id", "CLM-WEB-001"
                )
                extracted_age = float(
                    get_value(vehicle, "age_years", 0)
                )
                extracted_engine = int(
                    get_value(vehicle, "engine_cc", 0)
                )
                extracted_policy = get_value(
                    policy, "policy_type", ""
                )
                extracted_ncb = int(
                    get_value(policy, "ncb_percentage", 0)
                )
                extracted_zero_dep = bool(
                    get_value(
                        policy,
                        "zero_depreciation_active",
                        False,
                    )
                )
                extracted_description = get_value(
                    claim,
                    "accident_description",
                    "",
                )
                extracted_excess = float(
                    get_value(
                        policy,
                        "compulsory_excess",
                        0,
                    )
                )

                final_claim_id = (
                    manual_claim_id.strip()
                    if manual_claim_id.strip()
                    else extracted_claim_id
                )
                final_age = (
                    float(manual_age)
                    if manual_age.strip()
                    else extracted_age
                )
                final_engine = (
                    int(float(manual_engine))
                    if manual_engine.strip()
                    else extracted_engine
                )
                final_ncb = (
                    int(float(manual_ncb))
                    if manual_ncb.strip()
                    else extracted_ncb
                )
                final_policy = (
                    manual_policy.strip()
                    if manual_policy.strip()
                    else extracted_policy
                )
                final_zero_dep = (
                    manual_zero_dep == "Active"
                    if manual_zero_dep != "Use extracted value"
                    else extracted_zero_dep
                )
                final_description = (
                    manual_description.strip()
                    if manual_description.strip()
                    else extracted_description
                )

                result = pipeline.run(
                    claim_id=final_claim_id,
                    vehicle_age_years=final_age,
                    engine_cc=final_engine,
                    vehicle_type=get_value(
                        vehicle, "vehicle_type", "private car"
                    ),
                    policy_type=final_policy,
                    ncb_percentage=final_ncb,
                    zero_depreciation_active=final_zero_dep,
                    line_items=pipeline_items,
                    compulsory_excess=extracted_excess,
                    accident_description=final_description,
                )

                st.session_state["result"] = result
                st.session_state["claim"] = claim
                st.session_state["privacy"] = privacy
                st.session_state["filename"] = uploaded_file.name

            st.success("Claim processed successfully.")

        except Exception as error:
            st.error(f"Processing failed: {error}")

        finally:
            if temp_path:
                try:
                    os.unlink(temp_path)
                except Exception:
                    pass


# ============================================================
# UPLOAD / MANUAL VERIFICATION
# ============================================================

section_title("📤 Upload Claim Document")

uploaded_file = st.file_uploader(
    "Upload a Motor OD garage estimate / claim PDF",
    type=["pdf"],
    key="claim_pdf_uploader",
)
if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

    section_title("✏️ Claim Details (Optional)")
    st.caption(
        "PDF values are used automatically. Fill a field only if you want "
        "to manually verify or override the extracted value."
    )

    m1, m2, m3 = st.columns(3)

    manual_claim_id = m1.text_input(
        "Claim ID",
        placeholder="Use extracted Claim ID",
    )

    manual_age = m2.text_input(
        "Vehicle Age (years)",
        placeholder="Use extracted value",
    )

    manual_engine = m3.text_input(
        "Engine Capacity (cc)",
        placeholder="Use extracted value",
    )

    m4, m5, m6 = st.columns(3)

    manual_ncb = m4.text_input(
        "NCB (%)",
        placeholder="Use extracted value",
    )

    manual_policy = m5.text_input(
        "Policy Type",
        placeholder="Use extracted value",
    )

    manual_zero_dep = m6.selectbox(
        "Zero Depreciation",
        ["Use extracted value", "Active", "Not Active"],
    )

    manual_description = st.text_area(
        "Accident Description",
        placeholder="Use extracted accident description, or enter a short description here...",
        height=90,
    )

    if st.button("🚀 PROCESS CLAIM", type="primary"):
        temp_path = None

        try:
            with st.spinner("Processing claim..."):
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf",
                ) as temp_file:
                    temp_file.write(uploaded_file.getbuffer())
                    temp_path = temp_file.name

                processor = PDFClaimProcessor()

                processed = processor.process(
                    file_path=temp_path,
                    claim_id="CLM-WEB-001",
                )

                claim = processed["claim"]
                privacy = processed["privacy"]

                vehicle = get_value(claim, "vehicle", {})
                policy = get_value(claim, "policy", {})
                line_items = get_value(claim, "line_items", [])

                pipeline_items = [
                    ClaimLineItem(
                        part_name=get_value(item, "part_name", ""),
                        category=get_value(item, "category", ""),
                        claimed_amount=float(
                            get_value(item, "claimed_amount", 0)
                        ),
                    )
                    for item in line_items
                ]

                pipeline = ClaimPipeline()

                extracted_claim_id = get_value(
                    claim, "claim_id", "CLM-WEB-001"
                )
                extracted_age = float(
                    get_value(vehicle, "age_years", 0)
                )
                extracted_engine = int(
                    get_value(vehicle, "engine_cc", 0)
                )
                extracted_policy = get_value(
                    policy, "policy_type", ""
                )
                extracted_ncb = int(
                    get_value(policy, "ncb_percentage", 0)
                )
                extracted_zero_dep = bool(
                    get_value(
                        policy,
                        "zero_depreciation_active",
                        False,
                    )
                )
                extracted_description = get_value(
                    claim,
                    "accident_description",
                    "",
                )
                extracted_excess = float(
                    get_value(
                        policy,
                        "compulsory_excess",
                        0,
                    )
                )

                final_claim_id = (
                    manual_claim_id.strip()
                    if manual_claim_id.strip()
                    else extracted_claim_id
                )
                final_age = (
                    float(manual_age)
                    if manual_age.strip()
                    else extracted_age
                )
                final_engine = (
                    int(float(manual_engine))
                    if manual_engine.strip()
                    else extracted_engine
                )
                final_ncb = (
                    int(float(manual_ncb))
                    if manual_ncb.strip()
                    else extracted_ncb
                )
                final_policy = (
                    manual_policy.strip()
                    if manual_policy.strip()
                    else extracted_policy
                )
                final_zero_dep = (
                    manual_zero_dep == "Active"
                    if manual_zero_dep != "Use extracted value"
                    else extracted_zero_dep
                )
                final_description = (
                    manual_description.strip()
                    if manual_description.strip()
                    else extracted_description
                )

                result = pipeline.run(
                    claim_id=final_claim_id,
                    vehicle_age_years=final_age,
                    engine_cc=final_engine,
                    vehicle_type=get_value(
                        vehicle, "vehicle_type", "private car"
                    ),
                    policy_type=final_policy,
                    ncb_percentage=final_ncb,
                    zero_depreciation_active=final_zero_dep,
                    line_items=pipeline_items,
                    compulsory_excess=extracted_excess,
                    accident_description=final_description,
                )

                st.session_state["result"] = result
                st.session_state["claim"] = claim
                st.session_state["privacy"] = privacy
                st.session_state["filename"] = uploaded_file.name

            st.success("Claim processed successfully.")

        except Exception as error:
            st.error(f"Processing failed: {error}")

        finally:
            if temp_path:
                try:
                    os.unlink(temp_path)
                except Exception:
                    pass


# ============================================================
# LOAD CURRENT RESULT
# ============================================================

result = st.session_state.get("result")
claim = st.session_state.get("claim")
privacy = st.session_state.get("privacy")

if not result or not claim:
    st.info(
        "Upload a claim PDF and click PROCESS CLAIM to start the adjudication workflow."
    )
    st.stop()

calculation = result.get("calculation", {})
fraud = result.get("fraud", {})
guardrail = result.get("guardrail", {})
deductible = result.get("deductible_reconciliation", {})
adjudication = result.get("adjudication", "")

vehicle = get_value(claim, "vehicle", {})
policy = get_value(claim, "policy", {})
line_items = get_value(claim, "line_items", [])
accident_description = get_value(
    claim,
    "accident_description",
    "",
)


# ============================================================
# DASHBOARD
# ============================================================

if selected_page == "🏠 Dashboard":

    section_title("📊 Claim Overview")

    c1, c2, c3, c4 = st.columns(4)

    dashboard_metrics = [
        (c1, "Claimed", calculation.get("total_claimed", 0)),
        (c2, "Depreciation", calculation.get("total_depreciation", 0)),
        (
            c3,
            "Deductible",
            calculation.get("deductible", 0),
        ),
        (
            c4,
            "Final Payable",
            calculation.get("final_payable", 0),
        ),
    ]

    for column, label, value in dashboard_metrics:
        with column:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{money(value)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    section_title("⚖️ Final Decision")

    final_decision = guardrail.get(
        "final_decision",
        "UNKNOWN",
    )

    decision_icon = {
        "APPROVE": "✅",
        "REJECT": "⛔",
        "REFER_TO_HUMAN": "⚠️",
    }.get(final_decision, "❓")

    st.markdown(
        f"""
        <div class="decision {decision_class(final_decision)}">
            {decision_icon} {final_decision.replace("_", " ")}
        </div>
        """,
        unsafe_allow_html=True,
    )

    rdata = fraud.get("risk_score", {})
    risk_score = rdata.get("risk_score", 0)
    risk_level = rdata.get("risk_level", "LOW")

    section_title("🛡️ Risk Snapshot")

    r1, r2, r3 = st.columns(3)

    with r1:
        st.markdown(
            f"""
            <div class="{risk_class(risk_level)}">
                <div class="metric-label">Fraud Risk Score</div>
                <div class="risk-score">{risk_score}/100</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with r2:
        st.markdown(
            f"""
            <div class="{risk_class(risk_level)}">
                <div class="risk-label">{risk_level} RISK</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with r3:
        match = deductible.get("match", True)
        if match:
            st.success("✓ Deductible Reconciliation: MATCH")
        else:
            st.error("✗ Deductible Reconciliation: MISMATCH")

    section_title("📌 Claim Snapshot")

    s1, s2 = st.columns(2)

    with s1:
        st.markdown(
            f"""
            **Claim ID:** {get_value(claim, "claim_id", "N/A")}  
            **Vehicle:** {float(get_value(vehicle, "age_years", 0)):.2f} years  
            **Engine:** {get_value(vehicle, "engine_cc", 0)} cc  
            **Vehicle Type:** {get_value(vehicle, "vehicle_type", "N/A")}
            """
        )

    with s2:
        st.markdown(
            f"""
            **Policy:** {get_value(policy, "policy_type", "N/A")}  
            **NCB:** {get_value(policy, "ncb_percentage", 0)}%  
            **Zero Depreciation:** {"Active" if get_value(policy, "zero_depreciation_active", False) else "Not Active"}  
            **Document:** {st.session_state.get("filename", "N/A")}
            """
        )


# ============================================================
# CLAIM DETAILS
# ============================================================

elif selected_page == "📄 Claim Details":

    section_title("📄 Claim Details")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Claim ID", get_value(claim, "claim_id", "N/A"))

    with c2:
        st.metric(
            "Vehicle Age",
            f'{float(get_value(vehicle, "age_years", 0)):.2f} yrs',
        )

    with c3:
        st.metric(
            "Engine",
            f'{get_value(vehicle, "engine_cc", 0)} cc',
        )

    with c4:
        st.metric(
            "NCB",
            f'{get_value(policy, "ncb_percentage", 0)}%',
        )

    section_title("🛡️ Policy Information")

    p1, p2, p3 = st.columns(3)

    with p1:
        st.markdown("**Policy Type**")
        st.write(get_value(policy, "policy_type", "N/A"))

    with p2:
        st.markdown("**Zero Depreciation**")
        if get_value(policy, "zero_depreciation_active", False):
            st.success("Active")
        else:
            st.warning("Not Active")

    with p3:
        st.markdown("**Compulsory Excess**")
        st.write(
            money(get_value(policy, "compulsory_excess", 0))
        )

    section_title("🚧 Accident Description")
    st.markdown(
        f'<div class="status-box">{accident_description or "Not provided"}</div>',
        unsafe_allow_html=True,
    )

    section_title("🔧 Claimed Line Items")

    rows = []

    for item in line_items:
        rows.append(
            {
                "Part": get_value(item, "part_name", ""),
                "Category": get_value(item, "category", ""),
                "Claimed Amount": money(
                    get_value(item, "claimed_amount", 0)
                ),
            }
        )

    if rows:
        st.dataframe(
            rows,
            use_container_width=True,
            hide_index=True,
        )


# ============================================================
# ASSESSMENT
# ============================================================

elif selected_page == "🧮 Assessment":

    section_title("🧮 Deterministic Claim Assessment")

    m1, m2, m3, m4, m5 = st.columns(5)

    metrics = [
        (m1, "Total Claimed", calculation.get("total_claimed", 0)),
        (
            m2,
            "Depreciation",
            calculation.get("total_depreciation", 0),
        ),
        (
            m3,
            "After Depreciation",
            calculation.get("total_after_depreciation", 0),
        ),
        (m4, "Deductible", calculation.get("deductible", 0)),
        (
            m5,
            "Final Payable",
            calculation.get("final_payable", 0),
        ),
    ]

    for column, label, value in metrics:
        with column:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{money(value)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    section_title("🔧 Line-item Calculation")

    calculation_rows = []

    for item in calculation.get("line_items", []):
        calculation_rows.append(
            {
                "Part": item.get("part_name", ""),
                "Category": item.get("category", ""),
                "Claimed": money(item.get("claimed_amount", 0)),
                "Depreciation": (
                    f'{float(item.get("depreciation_rate", 0)) * 100:.0f}%'
                ),
                "Depreciation Amount": money(
                    item.get("depreciation_amount", 0)
                ),
                "Payable": money(
                    item.get("payable_amount", 0)
                ),
            }
        )

    if calculation_rows:
        st.dataframe(
            calculation_rows,
            use_container_width=True,
            hide_index=True,
        )

    section_title("🧾 Deductible Reconciliation")

    d1, d2, d3 = st.columns(3)

    with d1:
        st.metric(
            "Policy Excess",
            money(deductible.get("policy_excess", 0)),
        )

    with d2:
        st.metric(
            "RAG Deductible",
            money(deductible.get("rag_deductible", 0)),
        )

    with d3:
        if deductible.get("match", True):
            st.success("✓ MATCH")
        else:
            st.error("✗ MISMATCH")

    with st.expander("View deterministic calculation data"):
        st.json(calculation)


# ============================================================
# FRAUD & RISK
# ============================================================

elif selected_page == "🛡️ Fraud & Risk":

    section_title("🛡️ Fraud Risk Assessment")

    rdata = fraud.get("risk_score", {})
    risk_score = rdata.get("risk_score", 0)
    risk_level = rdata.get("risk_level", "LOW")
    reasons = rdata.get("reasons", [])

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            f"""
            <div class="{risk_class(risk_level)}">
                <div class="metric-label">Risk Score</div>
                <div class="risk-score">{risk_score}/100</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            f"""
            <div class="{risk_class(risk_level)}">
                <div class="risk-label">{risk_level} RISK</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c3:
        st.markdown("**Risk Reasons**")
        if reasons:
            for reason in reasons:
                st.write(f"• {reason}")
        else:
            st.write("No risk reasons detected.")

    section_title("🔍 Individual Fraud Checks")

    fraud_sections = [
        ("Damage Mismatch", fraud.get("damage_mismatch", {})),
        ("NCB Anomaly", fraud.get("ncb_anomaly", {})),
        ("Pre-existing Damage", fraud.get("preexisting_damage", {})),
        ("Claim Anomaly", fraud.get("claim_anomaly", {})),
        ("Claim Timing", fraud.get("claim_timing", {})),
    ]

    for title, data in fraud_sections:
        level = data.get("risk", "LOW")

        with st.expander(f"{title} — {level}"):
            st.json(data)


# ============================================================
# AI ADJUDICATION
# ============================================================

elif selected_page == "🤖 AI Adjudication":

    section_title("🤖 AI Adjudication")

    final_decision = guardrail.get(
        "final_decision",
        "UNKNOWN",
    )

    icon = {
        "APPROVE": "✅",
        "REJECT": "⛔",
        "REFER_TO_HUMAN": "⚠️",
    }.get(final_decision, "❓")

    st.markdown(
        f"""
        <div class="decision {decision_class(final_decision)}">
            {icon} {final_decision.replace("_", " ")}
        </div>
        """,
        unsafe_allow_html=True,
    )

    if guardrail.get("guardrail_triggered", False):
        with st.expander("🛡️ Decision Guardrail"):
            st.warning(
                "The deterministic guardrail modified or validated "
                "the AI decision."
            )

            for reason in guardrail.get("reasons", []):
                st.write(f"• {reason}")

    section_title("📋 AI Assessment Report")

    with st.container(border=True):
        st.markdown(adjudication)

    with st.expander("View guardrail data"):
        st.json(guardrail)


# ============================================================
# PRIVACY & AUDIT
# ============================================================

elif selected_page == "🔒 Privacy & Audit":

    section_title("🔒 Privacy & PII Protection")

    detection_count = len(
        privacy.get("detections", [])
    ) if privacy else 0

    c1, c2 = st.columns(2)

    with c1:
        if detection_count:
            st.success(
                f"✓ {detection_count} sensitive value(s) detected and masked."
            )
        else:
            st.info("No PII detected in this document.")

    with c2:
        st.markdown(
            f"""
            <div class="status-box">
                <b>Document</b><br>
                {st.session_state.get("filename", "N/A")}<br><br>
                <b>Claim ID</b><br>
                {get_value(claim, "claim_id", "N/A")}
            </div>
            """,
            unsafe_allow_html=True,
        )

    with st.expander("View Privacy Processing"):
        st.json(privacy)

    section_title("📝 Audit Information")

    audit_path = (
        f'data/audit/{get_value(claim, "claim_id", "CLM-WEB-001")}.json'
    )

    st.markdown(
        f"""
        <div class="status-box">
            <b>Audit record location</b><br>
            {audit_path}<br><br>
            The adjudication workflow records the extracted claim,
            privacy detection count, deterministic calculation and
            AI adjudication result.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Developer: View Complete Result"):
        st.json(result)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Motor OD Adjudicator • AI-assisted Motor Own Damage Claim Assessment "
    "• Synthetic development environment"
)
