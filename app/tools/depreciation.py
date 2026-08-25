def get_metal_depreciation_rate(vehicle_age_years: float) -> float:
    """
    Return the synthetic development depreciation rate
    for metal parts.

    IMPORTANT:
    These values are for development/testing only.
    """

    if vehicle_age_years <= 0.5:
        return 0.00

    if vehicle_age_years <= 1:
        return 0.05

    if vehicle_age_years <= 2:
        return 0.15

    if vehicle_age_years <= 4:
        return 0.25

    if vehicle_age_years <= 5:
        return 0.35

    if vehicle_age_years <= 10:
        return 0.40

    return 0.50


def get_part_depreciation_rate(
    category: str,
    vehicle_age_years: float,
) -> float:
    """
    Return depreciation rate based on part category.

    Categories:
        metal
        plastic
        rubber
        nylon
        glass
        labour
    """

    category = category.lower().strip()

    if category == "metal":
        return get_metal_depreciation_rate(
            vehicle_age_years
        )

    if category in {
        "plastic",
        "rubber",
        "nylon",
    }:
        return 0.50

    if category == "glass":
        return 0.00

    if category == "labour":
        return 0.00

    raise ValueError(
        f"Unsupported part category: {category}"
    )