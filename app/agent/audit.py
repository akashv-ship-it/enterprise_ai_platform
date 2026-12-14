import json
from datetime import datetime
from pathlib import Path


class AuditLogger:

    def __init__(self):
        self.log_file = Path("reports/audit.log")
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

    def log(self, action, details):

        record = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "details": details
        }

        with open(self.log_file, "a", encoding="utf-8") as file:
            file.write(json.dumps(record) + "\n")

        return record