# ChappieFund Monitoring Cron / Heartbeat Plan

Installed on Chappie's host under the current user crontab with marker
`CHAPPIEFUND_MONITOR_*`.

Runtime files:
- Monitor script: `/opt/chappie/workspace/projects/chappie-fund/chappiefund_monitor.py`
- Watchlist config: `/opt/chappie/workspace/projects/chappie-fund/config/watchlist.json`
- Reports: `/opt/chappie/workspace/projects/chappie-fund/reports/`
- Logs: `/opt/chappie/workspace/projects/chappie-fund/logs/monitor.log`
- Latest report pointer: `/opt/chappie/workspace/projects/chappie-fund/state/latest_report_path.txt`

Schedule, UTC:

```cron
# Dedicated deep market-open heartbeat: 13:30 UTC / 09:30 ET weekdays.
30 13 * * 1-5 /opt/chappie/workspace/projects/chappie-fund/chappiefund_monitor.py --kind market_open >> /opt/chappie/workspace/projects/chappie-fund/logs/monitor.log 2>&1
# Frequent paper status during US market hours, weekdays: every 30 min 14:00-20:30 UTC after open.
*/30 14-20 * * 1-5 /opt/chappie/workspace/projects/chappie-fund/chappiefund_monitor.py --kind status >> /opt/chappie/workspace/projects/chappie-fund/logs/monitor.log 2>&1
# Pre-market internet/news scan: 12:45 UTC / 08:45 ET weekdays.
45 12 * * 1-5 /opt/chappie/workspace/projects/chappie-fund/chappiefund_monitor.py --kind news >> /opt/chappie/workspace/projects/chappie-fund/logs/monitor.log 2>&1
# Twice-daily report: 12:00 UTC and 00:00 UTC.
0 0,12 * * * /opt/chappie/workspace/projects/chappie-fund/chappiefund_monitor.py --kind 12h >> /opt/chappie/workspace/projects/chappie-fund/logs/monitor.log 2>&1
# Daily post-close report: 21:15 UTC / 17:15 ET weekdays.
15 21 * * 1-5 /opt/chappie/workspace/projects/chappie-fund/chappiefund_monitor.py --kind daily >> /opt/chappie/workspace/projects/chappie-fund/logs/monitor.log 2>&1
# Weekly review: Sunday 22:00 UTC.
0 22 * * 0 /opt/chappie/workspace/projects/chappie-fund/chappiefund_monitor.py --kind weekly >> /opt/chappie/workspace/projects/chappie-fund/logs/monitor.log 2>&1
```

Alert policy:
- Post to operator only for fills/rejects, drawdown breach, order/account block,
  material news shock, or daily/weekly scheduled reports.
- Do not spam unchanged snapshots.
- X/social scraping remains disabled unless an approved API/export is configured.
