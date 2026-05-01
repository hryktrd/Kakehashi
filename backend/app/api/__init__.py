from fastapi import APIRouter

from app.api.routes.issues import router as issues_router
from app.api.routes.jobs import router as jobs_router
from app.api.routes.prs import router as prs_router
from app.api.routes.audit import router as audit_router
from app.api.routes.settings_routes import router as settings_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(issues_router)
api_router.include_router(jobs_router)
api_router.include_router(prs_router)
api_router.include_router(audit_router)
api_router.include_router(settings_router)
