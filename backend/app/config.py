import os
from pydantic import BaseModel

class Settings(BaseModel):
    PROJECT_NAME: str = "RL Tech Enterprise Platform API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api"
    # Origens autorizadas a chamar a API: variável CORS_ORIGINS (separadas por vírgula) ou, por omissão, o domínio
    # oficial e o ambiente local. Sem "*": outros sites não leem as respostas da API.
    CORS_ORIGINS: list[str] = [o.strip() for o in os.getenv(
        "CORS_ORIGINS",
        "https://rltechtasks.com,https://www.rltechtasks.com,http://localhost:5173,http://127.0.0.1:5173,http://localhost:3000,http://127.0.0.1:3000",
    ).split(",") if o.strip()]
    PORT: int = int(os.getenv("PORT", "8000"))
    HOST: str = os.getenv("HOST", "0.0.0.0")

settings = Settings()
