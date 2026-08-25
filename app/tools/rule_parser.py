import re


def parse_depreciation_rate(
    retrieved_text: str,
    vehicle_age_years: float,
    category: str,
) -> float:
    """
    Extract a depreciation rate from retrieved IMT text.

    This parser is intentionally conservative. If a matching
    rule cannot be identified, it raises an error instead of
    guessing.
    """

    category = category.lower().strip()

    # Fixed material categories
    if category in {"plastic", "rubber", "nylon"}:
        match = re.search(
            r"Plastic\s*/\s*Nylon\s*/\s*Rubber Parts:\s*"
            r"(\d+)% depreciation",
            retrieved_text,
            re.IGNORECASE,
        )

        if match:
            return float(match.group(1)) / 100

    if category == "glass":
        match = re.search(
            r"Glass Parts:\s*"
            r"(\d+)% depreciation",
            retrieved_text,
            re.IGNORECASE,
        )

        if match:
            return float(match.group(1)) / 100

    if category == "labour":
        return 0.0

    # Metal age-based rules
    if category == "metal":

        pattern = re.compile(
            r"Vehicle age above "
            r"([\d.]+) years "
            r"and up to "
            r"([\d.]+) years:\s*"
            r"(\d+)% depreciation",
            re.IGNORECASE,
        )

        for match in pattern.finditer(
            retrieved_text
        ):

            lower_age = float(match.group(1))
            upper_age = float(match.group(2))
            rate = float(match.group(3)) / 100

            if (
                vehicle_age_years > lower_age
                and vehicle_age_years <= upper_age
            ):
                return rate

        # Special first-year rule
        match = re.search(
            r"Vehicle age above 6 months "
            r"and up to 1 year:\s*(\d+)% depreciation",
            retrieved_text,
            re.IGNORECASE,
        )

        if match and vehicle_age_years <= 1:
            return float(match.group(1)) / 100

        # Up to 6 months
        match = re.search(
            r"Vehicle age up to 6 months:\s*"
            r"(\d+)% depreciation",
            retrieved_text,
            re.IGNORECASE,
        )

        if match and vehicle_age_years <= 0.5:
            return float(match.group(1)) / 100

    raise ValueError(
        "No applicable depreciation rule could be "
        "safely extracted from the retrieved evidence."
    )


def parse_deductible(
    retrieved_text: str,
    engine_cc: int,
) -> float:
    """
    Extract the applicable deductible from retrieved
    deductible evidence.
    """

    pattern = re.compile(
        r"Engine capacity up to 1500cc:\s*"
        r"Compulsory deductible:\s*INR\s*(\d+)",
        re.IGNORECASE,
    )

    match = pattern.search(
        retrieved_text
    )

    if match and engine_cc <= 1500:
        return float(match.group(1))

    pattern = re.compile(
        r"Engine capacity above 1500cc:\s*"
        r"Compulsory deductible:\s*INR\s*(\d+)",
        re.IGNORECASE,
    )

    match = pattern.search(
        retrieved_text
    )

    if match and engine_cc > 1500:
        return float(match.group(1))

    raise ValueError(
        "No applicable deductible rule could be "
        "safely extracted from the retrieved evidence."
    )