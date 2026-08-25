def calculate_compulsory_deductible(
    engine_cc: int,
    vehicle_type: str = "private car",
) -> float:
    """
    Calculate the synthetic development compulsory
    deductible.

    IMPORTANT:
    These values are for development/testing only.
    """

    vehicle_type = vehicle_type.lower().strip()

    if vehicle_type != "private car":
        raise ValueError(
            f"Unsupported vehicle type: {vehicle_type}"
        )

    if engine_cc <= 1500:
        return 1000.0

    return 2000.0