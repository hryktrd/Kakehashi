from __future__ import annotations

import json

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import encrypt_secret
from app.models.settings import ConnectorSetting, PolicyRule
from app.schemas.settings import (
    ConnectorSettingIn,
    ConnectorSettingOut,
    PolicyRuleIn,
    PolicyRuleOut,
)

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("/connectors", response_model=list[ConnectorSettingOut])
async def list_connectors(db: AsyncSession = Depends(get_db)) -> list[ConnectorSetting]:
    result = await db.execute(select(ConnectorSetting))
    return list(result.scalars().all())


@router.post("/connectors", response_model=ConnectorSettingOut, status_code=201)
async def create_connector(body: ConnectorSettingIn, db: AsyncSession = Depends(get_db)) -> ConnectorSetting:
    encrypted = encrypt_secret(json.dumps(body.secrets)) if body.secrets else None
    setting = ConnectorSetting(
        connector_type=body.connector_type,
        name=body.name,
        config=body.config,
        encrypted_secrets=encrypted,
    )
    db.add(setting)
    await db.commit()
    await db.refresh(setting)
    return setting


@router.delete("/connectors/{setting_id}", status_code=204)
async def delete_connector(setting_id: str, db: AsyncSession = Depends(get_db)) -> None:
    result = await db.execute(select(ConnectorSetting).where(ConnectorSetting.id == setting_id))
    setting = result.scalar_one_or_none()
    if not setting:
        raise HTTPException(status_code=404, detail="設定が見つかりません")
    await db.delete(setting)
    await db.commit()


@router.get("/policies", response_model=list[PolicyRuleOut])
async def list_policies(db: AsyncSession = Depends(get_db)) -> list[PolicyRule]:
    result = await db.execute(select(PolicyRule))
    return list(result.scalars().all())


@router.post("/policies", response_model=PolicyRuleOut, status_code=201)
async def create_policy(body: PolicyRuleIn, db: AsyncSession = Depends(get_db)) -> PolicyRule:
    rule = PolicyRule(name=body.name, rule_type=body.rule_type, condition=body.condition)
    db.add(rule)
    await db.commit()
    await db.refresh(rule)
    return rule


@router.delete("/policies/{rule_id}", status_code=204)
async def delete_policy(rule_id: str, db: AsyncSession = Depends(get_db)) -> None:
    result = await db.execute(select(PolicyRule).where(PolicyRule.id == rule_id))
    rule = result.scalar_one_or_none()
    if not rule:
        raise HTTPException(status_code=404, detail="ルールが見つかりません")
    await db.delete(rule)
    await db.commit()
