def format_claim_memory(
    vehicle_age: str,
    engine_cc: int,
    policy_type: str,
    zero_depreciation: bool,
    ncb_percentage: int,
) -> list[str]:
    """
    Convert safe claim information into concise
    memory facts.

    The claim ID is intentionally not stored as a
    memory fact because it is already used as the
    Mem0 user_id.
    """

    zero_dep_status = (
        "active"
        if zero_depreciation
        else "not active"
    )

    return [
        f"Vehicle age: {vehicle_age}",
        f"Engine capacity: {engine_cc}cc",
        f"Policy type: {policy_type}",
        f"Zero depreciation coverage: {zero_dep_status}",
        f"NCB: {ncb_percentage}%",
    ]