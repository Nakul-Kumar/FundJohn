# Chappie Fund Upgrade Plan

## Goal
Turn FundJohn into a production-grade, mobile-ready paper-trading/research platform where users can securely connect broker accounts such as Alpaca first, and Robinhood only if a safe/legal integration path exists.

## Non-negotiables
- Paper-first. No live trading until operator approval and evidence gates pass.
- No broker secrets in git, Discord, logs, screenshots, or LLM prompts.
- Every strategy promotion must survive realistic costs, slippage, walk-forward validation, and paper-forward reconciliation.
- Broker integrations must use OAuth or encrypted server-side credential vaulting. Never store raw user passwords.

## Phase 0 — Fork hygiene and safety
1. Rotate/move hardcoded Discord webhooks and any exposed secrets into env/config.
2. Add `.env.example` with placeholders only.
3. Add secret scanning in CI.
4. Document local setup and paper-mode boot.
5. Add a read-only Alpaca health check.

## Phase 1 — Backtest V2
1. Transaction costs and slippage debited in every backtest path.
2. Realistic fill model: next-open/VWAP approximation, gap-through-stop handling, adverse same-bar target/stop ambiguity.
3. Portfolio-level mark-to-market accounting.
4. Purged walk-forward splits with embargo.
5. Deflated Sharpe / PBO / multiple-testing correction.
6. Point-in-time universe and feature availability checks.

## Phase 2 — Paper-forward evidence loop
1. Paper-vs-backtest reconciliation table.
2. Expected fill vs actual fill logging.
3. Slippage drift and order-rejection dashboards.
4. Auto-demotion on live paper drift, stale data, or drawdown breach.
5. Weekly promotion/demotion report.

## Phase 3 — Recursive ML layer
1. Bayesian strategy score with sample-size shrinkage.
2. Contextual bandit allocator in shadow mode.
3. Drift detectors for hit-rate, edge, slippage, and regime mismatch.
4. DRL allocator only as shadow experiment after simpler baselines exist.
5. Timestamped experiment ledger from research source → strategy → backtest → paper outcome.

## Phase 4 — Mobile-ready app architecture
### Backend
- API service for auth, portfolio state, research reports, strategy statuses, broker connections, and order approvals.
- Broker adapter interface: `BrokerConnection`, `AccountSnapshot`, `OrderIntent`, `ExecutionReport`.
- Alpaca first via official paper/live API keys or OAuth if available.
- Robinhood only through a compliant integration path; avoid password-based scraping.
- Encrypted secrets using KMS/Vault/libsodium; per-user key envelope.
- Audit log for every broker action.

### Mobile app
- React Native or Expo app.
- Login + device-level biometric unlock.
- Connect broker screen.
- Paper/live mode banner.
- Portfolio, exposure, strategy explanations, research feed, approval queue.
- Push alerts for broker rejects, drawdown, strategy demotion, and approval requests.
- “Explain this trade” view backed by stored evidence, not ad-hoc hallucination.

### Security model
- OAuth where possible.
- If API key entry is needed, encrypt immediately server-side and never echo it back.
- No raw broker credentials in mobile storage.
- Principle of least privilege: read-only connection before trading permission.
- Trading disabled by default for new users.
- Per-user kill switch and global kill switch.

## First commit candidates
1. Add this upgrade plan.
2. Add `docs/chappie-fund/SECURITY_BROKER_AUTH.md`.
3. Add secret-scan CI stub.
4. Patch hardcoded webhook config out of execution code.
5. Add Backtest V2 design doc before touching strategy logic.

## Recommended first engineering PR
“Safety + Backtest V2 foundation”:
- secret hygiene;
- formal backtest realism spec;
- cost/slippage model;
- adverse same-bar bracket handling;
- paper-vs-backtest reconciliation schema.
