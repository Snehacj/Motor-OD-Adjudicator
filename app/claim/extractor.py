import re

from app.claim.schemas import (
    ClaimData,
    VehicleInfo,
    PolicyInfo,
    ClaimItem,
)


def extract_claim_data(
    text: str,
    claim_id: str,
) -> ClaimData:

    # --------------------------------------------------
    # Vehicle age
    # --------------------------------------------------

    age_years_months = re.search(
        r"Vehicle\s+Age\s*:\s*"
        r"(\d+)\s*Years?"
        r"(?:\s+(\d+)\s*Months?)?",
        text,
        re.IGNORECASE,
    )

    if age_years_months:

        years = int(
            age_years_months.group(1)
        )

        months = int(
            age_years_months.group(2) or 0
        )

        vehicle_age = (
            years + (months / 12)
        )

    else:

        age_match = re.search(
            r"(\d+(?:\.\d+)?)\s*years?",
            text,
            re.IGNORECASE,
        )

        vehicle_age = (
            float(age_match.group(1))
            if age_match
            else 0.0
        )

    # --------------------------------------------------
    # Engine capacity
    # --------------------------------------------------

    engine_match = re.search(
        r"(\d{3,5})\s*cc",
        text,
        re.IGNORECASE,
    )

    engine_cc = (
        int(engine_match.group(1))
        if engine_match
        else 0
    )

    # --------------------------------------------------
    # Policy type
    # --------------------------------------------------

    if re.search(
        r"comprehensive.*private.*car",
        text,
        re.IGNORECASE,
    ):

        policy_type = (
            "Comprehensive Private Car Package Policy"
        )

    else:

        policy_type = "Unknown"

    # --------------------------------------------------
    # NCB
    # --------------------------------------------------

    ncb_match = re.search(
        r"NCB\s*[:\-]?\s*(\d+)\s*%",
        text,
        re.IGNORECASE,
    )

    ncb = (
        int(ncb_match.group(1))
        if ncb_match
        else 0
    )

    # --------------------------------------------------
    # Zero depreciation
    # --------------------------------------------------

    zero_dep_active = bool(
        re.search(
            r"(zero depreciation|nil depreciation|zero dep)"
            r".{0,50}"
            r"(active|yes|included)",
            text,
            re.IGNORECASE,
        )
    )

    # Explicit "No" should remain False.
    if re.search(
        r"(zero depreciation|nil depreciation|zero dep)"
        r"\s*:\s*no\b",
        text,
        re.IGNORECASE,
    ):

        zero_dep_active = False

    # --------------------------------------------------
    # Compulsory excess
    # --------------------------------------------------

    excess_match = re.search(
        r"Compulsory\s+Excess\s*:\s*"
        r"(?:Rs\.?|INR|₹)?\s*([\d,]+(?:\.\d+)?)",
        text,
        re.IGNORECASE,
    )

    compulsory_excess = (
        float(
            excess_match.group(1).replace(",", "")
        )
        if excess_match
        else 0.0
    )

    # --------------------------------------------------
    # Accident description
    # --------------------------------------------------

    accident_match = re.search(
        r"Accident\s+Description\s*:\s*"
        r"(.*?)(?=\n\s*Garage\s+Estimate\s+Items\s*:)",
        text,
        re.IGNORECASE | re.DOTALL,
    )

    if accident_match:

        accident_description = (
            accident_match.group(1)
            .strip()
        )

    else:

        accident_description = ""

    # --------------------------------------------------
    # Claim items
    # --------------------------------------------------

    items = []

    patterns = [
        (
            r"Front Bumper\s*\(Plastic\)\s*:\s*"
            r"Rs\.\s*([\d,]+)",
            "Front Bumper",
            "plastic",
        ),

        (
            r"Left Headlamp Assembly\s*\(Glass\)\s*:\s*"
            r"Rs\.\s*([\d,]+)",
            "Left Headlamp Assembly",
            "glass",
        ),

        (
            r"Front Left Fender\s*\(Metal\)\s*:\s*"
            r"Rs\.\s*([\d,]+)",
            "Front Left Fender",
            "metal",
        ),

        (
            r"Engine Sump Replacement\s*\(Mechanical\)\s*:\s*"
            r"Rs\.\s*([\d,]+)",
            "Engine Sump Replacement",
            "metal",
        ),

        (
            r"Bumper\s*&\s*Fender Painting Labour\s*:\s*"
            r"Rs\.\s*([\d,]+)",
            "Bumper & Fender Painting Labour",
            "labour",
        ),
    ]

    for pattern, part_name, category in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE,
        )

        if match:

            amount = float(
                match.group(1).replace(",", "")
            )

            items.append(
                ClaimItem(
                    part_name=part_name,
                    category=category,
                    claimed_amount=amount,
                )
            )

    # --------------------------------------------------
    # Build structured claim
    # --------------------------------------------------

    return ClaimData(
        claim_id=claim_id,

        vehicle=VehicleInfo(
            age_years=vehicle_age,
            engine_cc=engine_cc,
            vehicle_type="private car",
        ),

        policy=PolicyInfo(
            policy_type=policy_type,
            ncb_percentage=ncb,
            zero_depreciation_active=(
                zero_dep_active
            ),
            compulsory_excess=(
                compulsory_excess
            ),
        ),

        line_items=items,

        accident_description=(
            accident_description
        ),

        raw_text=text,
    )