"""FastAPI エンドポイントの結合テスト。DB は SQLite in-memory を使用。"""
import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.main import app
from app.core.database import Base, get_db

pytestmark = pytest.mark.asyncio

TEST_DB_URL = "sqlite+aiosqlite:///:memory:"


@pytest_asyncio.fixture
async def db_session():
    engine = create_async_engine(TEST_DB_URL)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    Session = async_sessionmaker(engine, expire_on_commit=False)
    async with Session() as session:
        yield session
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest_asyncio.fixture
async def client(db_session):
    async def override_db():
        yield db_session

    app.dependency_overrides[get_db] = override_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()


async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


async def test_list_issues_empty(client):
    resp = await client.get("/api/v1/issues/")
    assert resp.status_code == 200
    assert resp.json() == []


async def test_list_jobs_empty(client):
    resp = await client.get("/api/v1/jobs/")
    assert resp.status_code == 200
    assert resp.json() == []


async def test_list_prs_empty(client):
    resp = await client.get("/api/v1/prs/")
    assert resp.status_code == 200
    assert resp.json() == []


async def test_audit_empty(client):
    resp = await client.get("/api/v1/audit/")
    assert resp.status_code == 200
    assert resp.json() == []
