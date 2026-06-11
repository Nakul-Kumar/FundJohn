# Backtest V2 Implementation Notes

Implemented in this branch:

- Backtest trades now subtract one-way `cost_bps` twice as round-trip friction.
- Daily OHLC same-bar target+stop ambiguity now defaults to adverse stop-first behavior.
- Gross and net PnL are both retained per simulated trade.
- Backtest config metadata records `cost_bps` and `same_bar_policy`.
- A regression test covers same-bar adverse handling and round-trip cost drag.

Next implementation steps:

1. Replace approximated daily portfolio returns with true mark-to-market position accounting.
2. Add purged walk-forward runner with embargo windows.
3. Add deflated Sharpe and PBO metrics.
4. Add paper-vs-backtest reconciliation schema.
5. Add intraday-path model where minute/30m bars exist.
