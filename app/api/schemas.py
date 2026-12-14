from pydantic import BaseModel, Field


class ChurnRequest(BaseModel):
    customer_data: dict


class TicketRequest(BaseModel):
    text: str


class DocumentRequest(BaseModel):
    text: str


class SearchRequest(BaseModel):
    query: str
    limit: int = Field(default=5, ge=1, le=20)


class ChatRequest(BaseModel):
    session_id: str
    message: str


class AgentRequest(BaseModel):
    session_id: str
    goal: str


class ApprovalRequest(BaseModel):
    decision: str

class RevenueRequest(BaseModel):
    marketing_spend: float
    units_sold: int
    discount: float    