from presidio_anonymizer import AnonymizerEngine

from app.privacy.presidio_engine import (
    create_analyzer,
    SUPPORTED_ENTITIES,
)
from app.privacy.mapping_store import MappingStore


class PIIMasker:

    def __init__(self):
        self.analyzer = create_analyzer()
        self.anonymizer = AnonymizerEngine()
        self.mapping_store = MappingStore()

        self.counters = {}

    def _get_placeholder(self, entity_type: str) -> str:
        """
        Generate a unique placeholder for an entity.
        """

        self.counters[entity_type] = (
            self.counters.get(entity_type, 0) + 1
        )

        number = self.counters[entity_type]

        mapping = {
            "INDIAN_RC": f"<ANON_RC_VEHICLE_{number}>",
            "INDIAN_DL": f"<ANON_DL_{number}>",
            "INDIAN_VIN": f"<ANON_VIN_{number}>",
            "INDIAN_ENGINE_NUMBER": f"<ANON_ENGINE_{number}>",
            "PHONE_NUMBER": f"<ANON_PHONE_{number}>",
            "EMAIL_ADDRESS": f"<ANON_EMAIL_{number}>",
        }

        return mapping.get(
            entity_type,
            f"<ANON_{entity_type}_{number}>",
        )

    def _remove_overlapping_results(self, results):
        """
        Remove overlapping Presidio detections.

        If multiple recognizers detect the same text,
        keep only the highest-confidence result.
        """

        sorted_results = sorted(
            results,
            key=lambda x: (
                -x.score,
                -(x.end - x.start),
            ),
        )

        selected = []

        for result in sorted_results:

            overlaps = False

            for existing in selected:

                if (
                    result.start < existing.end
                    and result.end > existing.start
                ):
                    overlaps = True
                    break

            if not overlaps:
                selected.append(result)

        return sorted(
            selected,
            key=lambda x: x.start,
        )

    def mask(self, text: str) -> dict:
        """
        Detect and mask supported sensitive information.
        """

        if not text:
            return {
                "masked_text": "",
                "detections": [],
                "mapping": {},
            }

        results = self.analyzer.analyze(
            text=text,
            language="en",
            entities=SUPPORTED_ENTITIES,
        )

        # Remove overlapping detections.
        results = self._remove_overlapping_results(
            results
        )

        detections = []

        # Replace from right to left.
        masked_text = text

        for result in sorted(
            results,
            key=lambda x: x.start,
            reverse=True,
        ):

            original = text[
                result.start:result.end
            ]

            placeholder = self._get_placeholder(
                result.entity_type
            )

            self.mapping_store.add_mapping(
                original,
                placeholder,
            )

            detections.append(
                {
                    "entity_type": result.entity_type,
                    "original": original,
                    "placeholder": placeholder,
                    "start": result.start,
                    "end": result.end,
                    "score": result.score,
                }
            )

            masked_text = (
                masked_text[:result.start]
                + placeholder
                + masked_text[result.end:]
            )

        return {
            "masked_text": masked_text,
            "detections": detections,
            "mapping": self.mapping_store.get_all(),
        }