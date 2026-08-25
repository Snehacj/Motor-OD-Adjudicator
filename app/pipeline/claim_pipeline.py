from app.agents.adjudicator_agent import (
    AdjudicatorAgent,
)

from app.memory.claim_memory import (
    ClaimMemory,
)

from app.tools.schemas import (
    ClaimLineItem,
)

from app.tools.rag_calculator import (
    RAGGroundedCalculator,
)

from app.fraud.damage_mismatch import (
    detect_damage_mismatch,
)

from app.fraud.ncb_fraud import (
    detect_ncb_anomaly,
)

from app.fraud.preexisting_damage import (
    detect_preexisting_damage,
)

from app.fraud.anomaly_detector import (
    detect_claim_anomalies,
)

from app.fraud.timing_analyzer import (
    analyze_claim_timing,
)

from app.fraud.risk_scorer import (
    calculate_risk_score,
)
from app.guardrails.decision_guard import (
    apply_decision_guardrail,
)

class ClaimPipeline:

    def __init__(self):

        self.memory = ClaimMemory()
        self.calculator = RAGGroundedCalculator()
        self.agent = AdjudicatorAgent()

    def run(
        self,
        claim_id: str,
        vehicle_age_years: float,
        engine_cc: int,
        vehicle_type: str,
        policy_type: str,
        ncb_percentage: int,
        zero_depreciation_active: bool,
        line_items: list[ClaimLineItem],
        compulsory_excess: float = 0.0,
        accident_description: str = "",
        accident_date: str | None = None,
        claim_date: str | None = None,
    ) -> dict:

        # --------------------------------------------------
        # 1. Store safe claim memory
        # --------------------------------------------------

        memory_facts = [
            f"Vehicle age: {vehicle_age_years} years",
            f"Engine capacity: {engine_cc}cc",
            f"Policy type: {policy_type}",
            (
                "Zero depreciation coverage: "
                + (
                    "active"
                    if zero_depreciation_active
                    else "not active"
                )
            ),
            f"NCB: {ncb_percentage}%",
        ]

        self.memory.add_claim_facts(
            claim_id=claim_id,
            facts=memory_facts,
        )

        # --------------------------------------------------
        # 2. Retrieve claim memory
        # --------------------------------------------------

        memory_response = (
            self.memory.search_claim(
                claim_id=claim_id,
                query=(
                    "vehicle policy NCB "
                    "depreciation claim information"
                ),
                limit=10,
            )
        )

        claim_memory = memory_response.get(
            "results",
            [],
        )

        # --------------------------------------------------
        # 3. Run RAG-grounded calculation
        # --------------------------------------------------

        calculation = (
            self.calculator.calculate(
                line_items=line_items,
                vehicle_age_years=vehicle_age_years,
                engine_cc=engine_cc,
                vehicle_type=vehicle_type,
                zero_depreciation_active=(
                    zero_depreciation_active
                ),
            )
        )

        # --------------------------------------------------
        # 4. Reconcile policy excess with RAG deductible
        # --------------------------------------------------

        policy_excess = float(compulsory_excess)

        rag_deductible = float(
            calculation.deductible
        )

        if policy_excess > 0:
            deductible_match = (
                abs(
                    policy_excess
                    - rag_deductible
                )
                < 0.01
            )
        else:
            deductible_match = True

        deductible_reconciliation = {
            "policy_excess": policy_excess,
            "rag_deductible": rag_deductible,
            "match": deductible_match,
        }

        # --------------------------------------------------
        # 5. Fraud detection
        # --------------------------------------------------

        claim_items_dict = [
            item.model_dump()
            for item in line_items
        ]

        calculation_dict = (
            calculation.model_dump()
        )

        # 5A. Damage mismatch
        damage_result = detect_damage_mismatch(
            accident_description=(
                accident_description
            ),
            line_items=claim_items_dict,
        )

        # 5B. NCB anomaly
        ncb_result = detect_ncb_anomaly(
            ncb_percentage=ncb_percentage,
        )

        # 5C. Pre-existing damage
        preexisting_result = (
            detect_preexisting_damage(
                accident_description=(
                    accident_description
                ),
            )
        )

        # 5D. Numerical claim anomaly
        anomaly_result = detect_claim_anomalies(
            calculation=calculation_dict,
            line_items=claim_items_dict,
        )

        # 5E. Claim timing
        timing_result = analyze_claim_timing(
            accident_date=accident_date,
            claim_date=claim_date,
        )

        # 5F. Combined fraud score
        fraud_risk = calculate_risk_score(
            damage_result=damage_result,
            ncb_result=ncb_result,
            preexisting_result=(
                preexisting_result
            ),
            anomaly_result=anomaly_result,
            timing_result=timing_result,
        )

        fraud_result = {
            "damage_mismatch": damage_result,
            "ncb_anomaly": ncb_result,
            "preexisting_damage": (
                preexisting_result
            ),
            "claim_anomaly": anomaly_result,
            "claim_timing": timing_result,
            "risk_score": fraud_risk,
        }

        # --------------------------------------------------
        # 6. Run Groq adjudicator
        # --------------------------------------------------

        decision = self.agent.assess(
            claim_id=claim_id,
            vehicle_age_years=vehicle_age_years,
            engine_cc=engine_cc,
            vehicle_type=vehicle_type,
            policy_type=policy_type,
            ncb_percentage=ncb_percentage,
            zero_depreciation_active=(
                zero_depreciation_active
            ),
            claim_line_items=claim_items_dict,
            claim_memory=claim_memory,
            calculation_result=(
                calculation_dict
            ),
        )
        # --------------------------------------------------
        # 7. Apply final decision guardrail
        # --------------------------------------------------

        guardrail_result = (
            apply_decision_guardrail(
                adjudication=decision,
                calculation=calculation_dict,
                fraud_result=fraud_result,
                deductible_reconciliation=(
                    deductible_reconciliation
                ),
            )
        )

        # --------------------------------------------------
        # 7. Return complete result
        # --------------------------------------------------

        return {
            "claim_id": claim_id,
            "claim_memory": claim_memory,
            "calculation": calculation_dict,
            "deductible_reconciliation": (
                deductible_reconciliation
            ),
            "fraud": fraud_result,
            "adjudication": decision,
            "guardrail": guardrail_result,
        }