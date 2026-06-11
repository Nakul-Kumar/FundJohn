#!/usr/bin/env python3
"""Sanitized ChappieFund paper-account status reporter.

Reads Alpaca paper credentials from environment and prints a Markdown report.
No secrets are printed. Intended for cron/heartbeat reporting.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request
from decimal import Decimal


def _get(base: str, path: str, headers: dict[str, str]):
    req = urllib.request.Request(base.rstrip('/') + path, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


def _money(x) -> str:
    try:
        return f"${Decimal(str(x)):,.2f}"
    except Exception:
        return str(x)


def main() -> int:
    endpoint = os.environ.get('ALPACA_ENDPOINT') or os.environ.get('APCA_API_BASE_URL')
    key = os.environ.get('ALPACA_API_KEY') or os.environ.get('APCA_API_KEY_ID')
    secret = os.environ.get('ALPACA_API_SECRET') or os.environ.get('APCA_API_SECRET_KEY')
    if not endpoint or not key or not secret:
        print('Missing Alpaca paper environment: ALPACA_ENDPOINT, ALPACA_API_KEY, ALPACA_API_SECRET', file=sys.stderr)
        return 2

    headers = {'APCA-API-KEY-ID': key, 'APCA-API-SECRET-KEY': secret}
    account = _get(endpoint, '/account', headers)
    clock = _get(endpoint, '/clock', headers)
    positions = _get(endpoint, '/positions', headers)
    orders = _get(endpoint, '/orders?status=open&limit=100', headers)

    equity = Decimal(str(account.get('equity', '0')))
    last_equity = Decimal(str(account.get('last_equity', '0')))
    day_pnl = equity - last_equity
    day_pnl_pct = (day_pnl / last_equity * Decimal('100')) if last_equity else Decimal('0')

    print(f"# ChappieFund Paper Status — {dt.datetime.now(dt.UTC).isoformat(timespec='seconds')}")
    print()
    print(f"- Account status: `{account.get('status')}`")
    print(f"- Market open: `{clock.get('is_open')}` next open `{clock.get('next_open')}` next close `{clock.get('next_close')}`")
    print(f"- Equity: {_money(account.get('equity'))}")
    print(f"- Portfolio value: {_money(account.get('portfolio_value'))}")
    print(f"- Cash: {_money(account.get('cash'))}")
    print(f"- Buying power: {_money(account.get('buying_power'))}")
    print(f"- Day PnL: {_money(day_pnl)} ({day_pnl_pct:.2f}%)")
    print(f"- Trading blocked: `{account.get('trading_blocked')}` account blocked: `{account.get('account_blocked')}`")
    print()
    print('## Positions')
    if not positions:
        print('- none')
    for p in positions:
        print(f"- {p.get('symbol')}: qty `{p.get('qty')}`, market value {_money(p.get('market_value'))}, unrealized PnL {_money(p.get('unrealized_pl'))} ({p.get('unrealized_plpc')})")
    print()
    print('## Open orders')
    if not orders:
        print('- none')
    for o in orders:
        print(f"- {o.get('symbol')} {o.get('side')} {o.get('notional') or o.get('qty')} `{o.get('type')}/{o.get('time_in_force')}` status `{o.get('status')}` id `{o.get('id')}`")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
