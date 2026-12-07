import hmac
import os

from fastapi import APIRouter, Header, HTTPException, status
from app.schemas.lead import LeadCreate, LeadResponse
from app.services.lead_service import process_new_lead, get_all_leads

router = APIRouter(prefix="/leads", tags=["Leads & RFP"])

@router.post("", response_model=LeadResponse, status_code=status.HTTP_201_CREATED)
def create_lead(lead_in: LeadCreate):
    """
    Captura e qualifica requisições técnicas de projetos, orçamentos e RFPs.
    """
    return process_new_lead(lead_in)

@router.get("", status_code=status.HTTP_200_OK)
def list_leads(x_admin_token: str | None = Header(default=None)):
    """
    Lista leads capturados (uso administrativo). Exige o cabeçalho X-Admin-Token igual à variável de ambiente
    LEADS_ADMIN_TOKEN; sem essa variável definida, a rota não existe (404). O registo permanente é a planilha Google.
    """
    expected = os.getenv("LEADS_ADMIN_TOKEN", "")
    if not expected:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not Found")
    if not x_admin_token or not hmac.compare_digest(x_admin_token, expected):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token administrativo inválido.")
    return {"leads": get_all_leads()}
