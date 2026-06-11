"""Broker adapter contracts for ChappieFund.

Broker integrations must be explicit, auditable, and paper-first. The adapter
boundary keeps Alpaca/Robinhood/etc. out of strategy code and makes it possible
to gate trading permissions per user/account.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Literal, Protocol

OrderSide = Literal['buy', 'sell']
OrderType = Literal['market', 'limit']
TimeInForce = Literal['day', 'gtc']


@dataclass(frozen=True)
class AccountSnapshot:
    broker: str
    account_id: str
    status: str
    equity: Decimal
    cash: Decimal
    buying_power: Decimal
    paper: bool
    trading_blocked: bool


@dataclass(frozen=True)
class OrderIntent:
    symbol: str
    side: OrderSide
    notional: Decimal | None = None
    qty: Decimal | None = None
    order_type: OrderType = 'market'
    limit_price: Decimal | None = None
    time_in_force: TimeInForce = 'day'
    client_order_id: str | None = None
    rationale: str = ''


@dataclass(frozen=True)
class ExecutionReport:
    broker: str
    order_id: str
    client_order_id: str | None
    symbol: str
    side: OrderSide
    status: str
    submitted_at: str | None
    filled_qty: Decimal | None
    filled_avg_price: Decimal | None


class BrokerAdapter(Protocol):
    broker_name: str

    def account_snapshot(self) -> AccountSnapshot:
        """Return sanitized account state; never include secrets."""

    def submit_order(self, intent: OrderIntent, *, dry_run: bool = True) -> ExecutionReport | dict:
        """Submit or preview an order. Implementations must default dry_run=True."""
