from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class ConnectorSettingIn(BaseModel):
    connector_type: str
    name: str
    config: dict[str, Any] = {}
    secrets: dict[str, Any] = {}  # 平文で受け取り、暗号化して保存する


class ConnectorSettingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    connector_type: str
    name: str
    config: dict[str, Any]
    is_active: bool
    created_at: datetime
    updated_at: datetime


class PolicyRuleIn(BaseModel):
    name: str
    rule_type: str  # require_approval | block | allow
    condition: dict[str, Any] = {}


class PolicyRuleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    rule_type: str
    condition: dict[str, Any]
    is_active: bool
    created_at: datetime
