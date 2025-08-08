from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routers import project_routes

app = FastAPI(title="Project & User Story Manager")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 🔁 For development: allow all. Use specific origins in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(project_routes.router, prefix="/projects", tags=["Projects"])
