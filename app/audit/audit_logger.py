import json
from pathlib import Path

from app.audit.audit_schema import (
    AuditRecord,
)


class AuditLogger:

    def __init__(
        self,
        output_dir: str = "data/audit",
    ):

        self.output_dir = Path(
            output_dir
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(
        self,
        record: AuditRecord,
    ) -> str:

        output_file = (
            self.output_dir
            / f"{record.claim_id}.json"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                record.model_dump(),
                file,
                indent=2,
                ensure_ascii=False,
            )

        return str(output_file)