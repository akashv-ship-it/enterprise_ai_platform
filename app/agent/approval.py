import json
from app.database.connection import SessionLocal
from app.database.models import PendingAction


class ApprovalManager:

    def create_action(self, action_type, payload):

        db = SessionLocal()

        try:
            action = PendingAction(
                action_type=action_type,
                payload=json.dumps(payload),
                status="PENDING"
            )

            db.add(action)
            db.commit()
            db.refresh(action)

            return {
                "action_id": action.id,
                "status": action.status
            }

        finally:
            db.close()

    def approve_action(self, action_id, decision):

        if decision not in ["APPROVED", "REJECTED"]:
            return {"error": "Invalid decision"}

        db = SessionLocal()

        try:
            action = db.query(PendingAction).filter(
                PendingAction.id == action_id
            ).first()

            if not action:
                return {"error": "Action not found"}

            if action.status != "PENDING":
                return {"error": "Action already processed"}

            action.status = decision
            db.commit()

            return {
                "action_id": action.id,
                "status": action.status
            }

        finally:
            db.close()