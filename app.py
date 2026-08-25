import os
import tempfile

import streamlit as st

from app.claim.pdf_claim_processor import PDFClaimProcessor
from app.pipeline.claim_pipeline import ClaimPipeline
from app.tools.schemas import ClaimLineItem


# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------

st.set_page_config(
    page_title="Motor OD Adjudicator",
    page_icon="🚗",
    layout="wide",
)


# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    .main {
        background-color: #f7f8fa;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero {
        padding: 30px;
        border-radius: 20px;
        background: linear-gradient(
            135deg,
            #111827,
            #1f2937
        );
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        font-size: 38px;
        margin-bottom: 8px;
    }

    .hero p {
        font-size: 17px;
        color: #d1d5db;
    }

    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 3px 12px rgba(0,0,0,0.05);
    }

    .decision {
        padding: 18px;
        border-radius: 15px;
        background: #fff7ed;
        border: 1px solid #fed7aa;
        margin-top: 15px;
    }

    .risk-low {
        color: #15803d;
        font-weight: 700;
    }

    .risk-medium {
        color: #ca8a04;
        font-weight: 700;
    }

    .risk-high {
        color: #dc2626;
        font-weight: 700;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <h1>🚗 Motor OD Adjudicator</h1>
        <p>
            AI-assisted Motor Own Damage Claim Assessment
        </p>
        <p>
            Upload a garage estimate PDF and get claim extraction,
            deterministic calculation, fraud assessment and
            explainable adjudication.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:

    st.header("⚙️ System")

    st.success("Backend: Ready")

    st.write("### Modules")

    st.write("✅ PDF Processing")
    st.write("✅ PII Redaction")
    st.write("✅ Claim Extraction")
    st.write("✅ RAG Calculation")
    st.write("✅ Fraud Detection")
    st.write("✅ Decision Guardrail")
    st.write("✅ AI Adjudication")

    st.divider()

    st.caption(
        "Development system using synthetic policy "
        "and IMT knowledge sources."
    )


# ---------------------------------------------------------
# FILE UPLOAD
# ---------------------------------------------------------

st.subheader("📄 Upload Claim Document")

uploaded_file = st.file_uploader(
    "Upload a Motor OD garage estimate / claim PDF",
    type=["pdf"],
)


# ---------------------------------------------------------
# PROCESS CLAIM
# ---------------------------------------------------------

if uploaded_file is not None:

    st.success(
        f"Uploaded: {uploaded_file.name}"
    )

    if st.button(
        "🚀 Process Claim",
        type="primary",
        use_container_width=True,
    ):

        temp_path = None

        try:

            # -------------------------------------------------
            # Save uploaded PDF temporarily
            # -------------------------------------------------

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf",
            ) as temp_file:

                temp_file.write(
                    uploaded_file.getbuffer()
                )

                temp_path = temp_file.name

            # -------------------------------------------------
            # PROCESS PDF
            # -------------------------------------------------

            with st.spinner(
                "Processing claim PDF..."
            ):

                processor = PDFClaimProcessor()

                claim_result = processor.process(
                    file_path=temp_path,
                    claim_id="CLM-WEB-001",
                )

                claim = claim_result["claim"]

            st.success(
                "PDF processed successfully."
            )

            # -------------------------------------------------
            # CLAIM INFORMATION
            # -------------------------------------------------

            st.subheader("📋 Claim Information")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "Claim ID",
                    claim.claim_id,
                )

            with col2:
                st.metric(
                    "Vehicle Age",
                    f"{claim.vehicle.age_years:.2f} yrs",
                )

            with col3:
                st.metric(
                    "Engine",
                    f"{claim.vehicle.engine_cc} cc",
                )

            with col4:
                st.metric(
                    "NCB",
                    f"{claim.policy.ncb_percentage}%",
                )

            # -------------------------------------------------
            # POLICY
            # -------------------------------------------------

            st.subheader("🛡️ Policy Information")

            p1, p2, p3 = st.columns(3)

            with p1:
                st.write("**Policy Type**")
                st.write(
                    claim.policy.policy_type
                )

            with p2:
                st.write("**Zero Depreciation**")

                if claim.policy.zero_depreciation_active:
                    st.success("Active")
                else:
                    st.warning("Not Active")

            with p3:
                st.write("**Compulsory Excess**")
                st.write(
                    f"₹{claim.policy.compulsory_excess:,.2f}"
                )

            # -------------------------------------------------
            # LINE ITEMS
            # -------------------------------------------------

            st.subheader("🔧 Claim Line Items")

            items = []

            for item in claim.line_items:

                items.append(
                    {
                        "Part": item.part_name,
                        "Category": item.category,
                        "Claimed Amount": item.claimed_amount,
                    }
                )

            st.dataframe(
                items,
                use_container_width=True,
                hide_index=True,
            )

            # -------------------------------------------------
            # RUN PIPELINE
            # -------------------------------------------------

            st.subheader("⚙️ Running Adjudication")

            with st.spinner(
                "Running calculation, fraud detection and AI adjudication..."
            ):

                pipeline = ClaimPipeline()

                line_items = [
                    ClaimLineItem(
                        part_name=item.part_name,
                        category=item.category,
                        claimed_amount=item.claimed_amount,
                    )
                    for item in claim.line_items
                ]

                result = pipeline.run(
                    claim_id=claim.claim_id,

                    vehicle_age_years=(
                        claim.vehicle.age_years
                    ),

                    engine_cc=(
                        claim.vehicle.engine_cc
                    ),

                    vehicle_type=(
                        claim.vehicle.vehicle_type
                    ),

                    policy_type=(
                        claim.policy.policy_type
                    ),

                    ncb_percentage=(
                        claim.policy.ncb_percentage
                    ),

                    zero_depreciation_active=(
                        claim.policy
                        .zero_depreciation_active
                    ),

                    compulsory_excess=(
                        claim.policy
                        .compulsory_excess
                    ),

                    accident_description=(
                        getattr(
                            claim,
                            "accident_description",
                            "",
                        )
                    ),

                    line_items=line_items,
                )

            st.success(
                "Adjudication completed."
            )

            # -------------------------------------------------
            # CALCULATION
            # -------------------------------------------------

            calculation = result["calculation"]

            st.subheader("💰 Claim Calculation")

            c1, c2, c3, c4, c5 = st.columns(5)

            with c1:
                st.metric(
                    "Total Claimed",
                    f"₹{calculation['total_claimed']:,.2f}",
                )

            with c2:
                st.metric(
                    "Depreciation",
                    f"₹{calculation['total_depreciation']:,.2f}",
                )

            with c3:
                st.metric(
                    "After Depreciation",
                    f"₹{calculation['total_after_depreciation']:,.2f}",
                )

            with c4:
                st.metric(
                    "Deductible",
                    f"₹{calculation['deductible']:,.2f}",
                )

            with c5:
                st.metric(
                    "Final Payable",
                    f"₹{calculation['final_payable']:,.2f}",
                )

            # -------------------------------------------------
            # FRAUD
            # -------------------------------------------------

            fraud = result.get(
                "fraud",
                {},
            )

            risk_score = fraud.get(
                "risk_score",
                {},
            )

            risk_level = risk_score.get(
                "risk_level",
                "UNKNOWN",
            )

            risk_value = risk_score.get(
                "risk_score",
                0,
            )

            st.subheader("🔍 Fraud Risk Assessment")

            f1, f2, f3 = st.columns(3)

            with f1:
                st.metric(
                    "Risk Score",
                    f"{risk_value}/100",
                )

            with f2:

                if risk_level == "LOW":
                    st.markdown(
                        '<p class="risk-low">🟢 LOW RISK</p>',
                        unsafe_allow_html=True,
                    )

                elif risk_level == "MEDIUM":
                    st.markdown(
                        '<p class="risk-medium">🟡 MEDIUM RISK</p>',
                        unsafe_allow_html=True,
                    )

                else:
                    st.markdown(
                        '<p class="risk-high">🔴 HIGH RISK</p>',
                        unsafe_allow_html=True,
                    )

            with f3:
                st.write("**Reasons**")

                reasons = risk_score.get(
                    "reasons",
                    [],
                )

                if reasons:
                    for reason in reasons:
                        st.write(f"• {reason}")
                else:
                    st.write("None")

            # -------------------------------------------------
            # FRAUD DETAILS
            # -------------------------------------------------

            with st.expander(
                "View Fraud Detection Details"
            ):

                st.json(fraud)

            # -------------------------------------------------
            # DEDUCTIBLE RECONCILIATION
            # -------------------------------------------------

            reconciliation = result.get(
                "deductible_reconciliation",
                {},
            )

            st.subheader(
                "🧾 Deductible Reconciliation"
            )

            r1, r2, r3 = st.columns(3)

            with r1:
                st.metric(
                    "Policy Excess",
                    f"₹{reconciliation.get('policy_excess', 0):,.2f}",
                )

            with r2:
                st.metric(
                    "RAG Deductible",
                    f"₹{reconciliation.get('rag_deductible', 0):,.2f}",
                )

            with r3:

                if reconciliation.get(
                    "match",
                    False,
                ):
                    st.success("✓ Match")
                else:
                    st.error("✗ Mismatch")

            # -------------------------------------------------
            # DECISION
            # -------------------------------------------------

            guardrail = result.get(
                "guardrail",
                {},
            )

            final_decision = guardrail.get(
                "final_decision",
                "UNKNOWN",
            )

            original_decision = guardrail.get(
                "original_decision",
                "UNKNOWN",
            )

            st.subheader(
                "⚖️ Final Adjudication Decision"
            )

            if final_decision == "APPROVE":

                st.success(
                    f"✅ {final_decision}"
                )

            elif final_decision == "REJECT":

                st.error(
                    f"❌ {final_decision}"
                )

            else:

                st.warning(
                    f"⚠️ {final_decision}"
                )

            if (
                original_decision
                != final_decision
            ):

                st.info(
                    "Decision was modified by the "
                    "deterministic safety guardrail."
                )

            # -------------------------------------------------
            # AI RESPONSE
            # -------------------------------------------------

            st.subheader(
                "🤖 AI Adjudication Report"
            )

            st.markdown(
                result.get(
                    "adjudication",
                    "No adjudication response.",
                )
            )

            # -------------------------------------------------
            # RAW DATA
            # -------------------------------------------------

            with st.expander(
                "View Technical Result"
            ):

                st.json(result)

        except Exception as e:

            st.error(
                "An error occurred while processing "
                "the claim."
            )

            st.exception(e)

        finally:

            if temp_path and os.path.exists(
                temp_path
            ):

                os.remove(temp_path)


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.caption(
    "Motor OD Adjudicator • AI-assisted claim processing "
    "with deterministic calculation, fraud detection "
    "and decision guardrails"
)