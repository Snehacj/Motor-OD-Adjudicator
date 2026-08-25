def detect_damage_mismatch(
    accident_description: str,
    line_items: list[dict],
) -> dict:
    """
    Detect whether claimed parts are reasonably related
    to the accident description.

    The detector considers both:
    1. Explicit component mentions
    2. Accident location/context

    This avoids false positives when an accident description
    identifies a location such as "front left corner" without
    explicitly naming every damaged component.
    """

    description = (
        accident_description or ""
    ).lower()

    # --------------------------------------------------
    # Accident location detection
    # --------------------------------------------------

    location_flags = {
        "front": (
            "front" in description
            or "front side" in description
        ),
        "rear": (
            "rear" in description
            or "back" in description
        ),
        "left": (
            "left" in description
        ),
        "right": (
            "right" in description
        ),
        "corner": (
            "corner" in description
        ),
        "underbody": (
            "underbody" in description
            or "bottom" in description
            or "underneath" in description
        ),
    }

    # --------------------------------------------------
    # Component keyword mapping
    # --------------------------------------------------

    component_keywords = {
        "bumper": [
            "bumper",
        ],
        "headlamp": [
            "headlamp",
            "headlight",
            "lamp",
        ],
        "fender": [
            "fender",
        ],
        "engine sump": [
            "sump",
            "engine sump",
        ],
        "painting": [
            "paint",
            "painting",
        ],
    }

    findings = []
    suspicious_items = []

    # --------------------------------------------------
    # Helper functions
    # --------------------------------------------------

    def explicit_component_match(
        component: str,
    ) -> list[str]:

        matched = []

        for keyword in component_keywords.get(
            component,
            [],
        ):

            if keyword in description:
                matched.append(keyword)

        return matched

    def location_supports_component(
        component: str,
    ) -> list[str]:

        support = []

        # Front bumper
        if component == "bumper":

            if location_flags["front"]:

                support.append(
                    "front-impact location"
                )

        # Headlamp
        elif component == "headlamp":

            if location_flags["front"]:

                support.append(
                    "front-impact location"
                )

            if location_flags["left"]:

                support.append(
                    "left-side location"
                )

            if location_flags["right"]:

                support.append(
                    "right-side location"
                )

            if location_flags["corner"]:

                support.append(
                    "corner-impact location"
                )

        # Fender
        elif component == "fender":

            if location_flags["front"]:

                support.append(
                    "front-impact location"
                )

            if location_flags["left"]:

                support.append(
                    "left-side location"
                )

            if location_flags["right"]:

                support.append(
                    "right-side location"
                )

            if location_flags["corner"]:

                support.append(
                    "corner-impact location"
                )

        # Engine sump
        elif component == "engine sump":

            if location_flags["underbody"]:

                support.append(
                    "underbody-impact location"
                )

            # A front impact can potentially affect
            # lower/front mechanical components, but
            # this is weaker evidence.
            elif location_flags["front"]:

                support.append(
                    "front-impact location"
                )

        # Painting
        elif component == "painting":

            # Painting is generally associated with
            # physical body damage.
            if (
                location_flags["front"]
                or location_flags["left"]
                or location_flags["right"]
                or location_flags["corner"]
            ):

                support.append(
                    "physical damage location"
                )

        return support

    # --------------------------------------------------
    # Analyze each claimed item
    # --------------------------------------------------

    for item in line_items:

        part_name = item.get(
            "part_name",
            "",
        )

        part = part_name.lower()

        matched = False
        matched_keywords = []
        location_support = []

        # ----------------------------------------------
        # Identify component
        # ----------------------------------------------

        component = None

        for candidate in component_keywords:

            if candidate in part:

                component = candidate
                break

        # ----------------------------------------------
        # Explicit evidence
        # ----------------------------------------------

        if component:

            matched_keywords = (
                explicit_component_match(
                    component
                )
            )

            if matched_keywords:

                matched = True

        # ----------------------------------------------
        # Location evidence
        # ----------------------------------------------

        if component:

            location_support = (
                location_supports_component(
                    component
                )
            )

            if location_support:

                matched = True

        # ----------------------------------------------
        # Generic fallback
        # ----------------------------------------------

        if not component:

            # Labour/other repair items may be supported
            # by a physical accident description.
            if any(
                [
                    location_flags["front"],
                    location_flags["rear"],
                    location_flags["left"],
                    location_flags["right"],
                    location_flags["corner"],
                    location_flags["underbody"],
                ]
            ):

                matched = True

                location_support.append(
                    "accident location present"
                )

        # ----------------------------------------------
        # Result
        # ----------------------------------------------

        if not matched:

            suspicious_items.append(
                part_name
            )

            findings.append(
                {
                    "part_name": part_name,
                    "status": "MISMATCH",
                    "reason": (
                        "Claimed item is not "
                        "explicitly or geographically "
                        "supported by the accident "
                        "description."
                    ),
                }
            )

        else:

            finding = {
                "part_name": part_name,
                "status": "MATCH",
            }

            if matched_keywords:

                finding[
                    "matched_keywords"
                ] = matched_keywords

            if location_support:

                finding[
                    "location_support"
                ] = location_support

            findings.append(
                finding
            )

    # --------------------------------------------------
    # Risk calculation
    # --------------------------------------------------

    if len(suspicious_items) >= 2:

        risk = "HIGH"

    elif len(suspicious_items) == 1:

        risk = "MEDIUM"

    else:

        risk = "LOW"

    return {
        "risk": risk,
        "suspicious_items": suspicious_items,
        "findings": findings,
    }