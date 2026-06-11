# Broker Auth Security Plan

## Alpaca
Preferred path: official Alpaca API / OAuth-style broker connection where available.

Rules:
- Never commit user API keys.
- Store encrypted server-side only.
- Restrict paper/live mode explicitly.
- Start read-only, require explicit trading enablement.
- Log every order intent, approval, submission, cancel, reject, and fill.

## Robinhood
Robinhood is higher risk because unofficial integrations often rely on password/MFA flows and may violate terms or create user-account risk.

Acceptable paths:
1. Official Robinhood API/OAuth if available for the target use case.
2. Plaid/SnapTrade-like account aggregation for read-only portfolio visibility.
3. Manual CSV/import path for research-only mode.

Do not ship:
- password scraping;
- MFA token collection by bot;
- credential storage in mobile app;
- automated Robinhood trading through unofficial endpoints without legal/terms review.

## Mobile app safeguards
- Biometric unlock for local session.
- Server-side encrypted broker credentials.
- No secrets in logs/analytics/crash reports.
- Per-user and global kill switches.
- Paper mode default.
- Explicit order preview and approval path.
