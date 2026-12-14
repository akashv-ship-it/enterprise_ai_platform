import os
import tempfile
import joblib
import pandas as pd

from fastapi import (
    APIRouter,
    Depends,
    Request,
    UploadFile,
    File,
    HTTPException
)

from app.api.schemas import (
    RevenueRequest,
    TicketRequest,
    ChurnRequest,
    DocumentRequest,
    SearchRequest,
    ChatRequest,
    AgentRequest,
    ApprovalRequest
)

from app.security.auth import verify_api_key
from app.security.rate_limit import RateLimiter

from app.rag.retriever import DocumentRetriever
from app.rag.service import RAGService
from app.rag.generator import RAGGenerator
from app.rag.memory import ConversationMemory

from app.agent.agent import EnterpriseAgent
from app.agent.approval import ApprovalManager

from app.document_analyzer.analyzer import DocumentAnalyzer
from app.document_analyzer.extractor import DocumentExtractor


router = APIRouter(
    dependencies=[Depends(verify_api_key)]
)

rate_limiter = RateLimiter()


def check_limit(request: Request):
    rate_limiter.check(request)


@router.post("/search")
def search_documents(data: SearchRequest, request: Request):
    check_limit(request)

    retriever = DocumentRetriever()

    return {
        "results": retriever.search(
            data.query,
            limit=data.limit
        )
    }


@router.post("/chat")
def chat(data: ChatRequest, request: Request):
    check_limit(request)

    memory = ConversationMemory()
    rag = RAGService()
    generator = RAGGenerator()

    result = rag.answer_context(data.message)

    if result["status"] == "NO_RESULTS":
        answer = "No relevant information found."
    else:
        answer = generator.generate(
            data.message,
            result["context"]
        )

    memory.save_message(data.session_id, "user", data.message)
    memory.save_message(data.session_id, "assistant", answer)

    return {
        "answer": answer,
        "sources": result["sources"]
    }


@router.post("/agent/run")
def run_agent(data: AgentRequest, request: Request):
    check_limit(request)

    agent = EnterpriseAgent()

    return agent.run(data.goal, data.session_id)


@router.post("/agent/approve/{action_id}")
def approve_action(
    action_id: int,
    data: ApprovalRequest,
    request: Request
):
    check_limit(request)

    manager = ApprovalManager()

    return manager.approve_action(
        action_id,
        data.decision
    )


@router.post("/analyze/document")
def analyze_document(data: DocumentRequest, request: Request):
    check_limit(request)

    analyzer = DocumentAnalyzer()

    return analyzer.analyze(data.text)


@router.post("/analyze/document/upload")
def analyze_uploaded_document(
    request: Request,
    file: UploadFile = File(...)
):
    check_limit(request)

    allowed_extensions = [".pdf", ".docx", ".txt"]

    extension = os.path.splitext(file.filename or "")[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are supported"
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False
        ) as temp_file:

            temp_file.write(file.file.read())
            temp_path = temp_file.name

        extractor = DocumentExtractor()
        text = extractor.extract_text(temp_path)

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="Document contains no readable text"
            )

        analyzer = DocumentAnalyzer()

        return analyzer.analyze(text)

    finally:
        if temp_path and os.path.exists(temp_path):
            os.unlink(temp_path)

        file.file.close()


@router.post("/predict/churn")
def predict_churn(data: ChurnRequest, request: Request):
    check_limit(request)

    model = joblib.load("models/churn_model.pkl")

    customer = pd.DataFrame([data.customer_data])

    prediction = int(model.predict(customer)[0])
    probability = float(model.predict_proba(customer)[0][1])

    return {
        "churn_prediction": prediction,
        "churn_probability": round(probability, 4),
        "status": "High Risk" if prediction == 1 else "Low Risk"
    }


@router.post("/predict/ticket")
def predict_ticket(data: TicketRequest, request: Request):
    check_limit(request)

    model = joblib.load("models/ticket_model.pkl")

    prediction = model.predict([data.text])[0]
    probabilities = model.predict_proba([data.text])[0]

    return {
        "category": str(prediction),
        "confidence": round(float(max(probabilities)), 4)
    }


@router.post("/predict/ticket/attributes")
def predict_ticket_attributes(data: TicketRequest, request: Request):
    check_limit(request)

    priority_model = joblib.load("models/priority_model.pkl")
    sentiment_model = joblib.load("models/sentiment_model.pkl")
    intent_model = joblib.load("models/intent_model.pkl")

    return {
        "priority": str(priority_model.predict([data.text])[0]),
        "sentiment": str(sentiment_model.predict([data.text])[0]),
        "intent": str(intent_model.predict([data.text])[0])
    }


@router.post("/predict/revenue")
def predict_revenue(data: RevenueRequest, request: Request):
    check_limit(request)

    model = joblib.load("models/revenue_model.pkl")

    revenue = model.predict(pd.DataFrame([{
        "marketing_spend": data.marketing_spend,
        "units_sold": data.units_sold,
        "discount": data.discount
    }]))[0]

    return {
        "predicted_revenue": round(float(revenue), 2)
    }