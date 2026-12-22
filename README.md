# ReportRegent™

**Automated reporting for your data warehouse, with CI/CD built in.** By [AI Runs on Data™](https://airunsondata.com).

Connect a warehouse, and ReportRegent learns how the data is already used, drafts the reports,
tests every change, delivers the right numbers to the right people, and keeps a record of
everything it published.

> **Status: planning (v0.0.2).** The repository structure is in place; the project is being built.
> Nothing below is released yet.

## Planned

1. **Connect:** a read-only login; only `SELECT` queries, with a time limit.
2. **Learn:** reads tables, views and past queries, and lists metrics that are calculated in more
   than one way (a Metrics Health Check).
3. **Build:** metrics and reports as small files in your Git repo, approved by a person.
4. **Test:** every change to a metric shows, on the pull request, which reports change and by how much.
5. **Deliver:** reports go out only when the data is complete and passes its checks.
6. **Track:** every published number can be explained and, if wrong, corrected.

SQL calculates every number. AI only suggests names, descriptions and questions.

## Example files

```yaml
# metrics/revenue.yml
name: revenue
dataset: orders
formula: sum(sales - refund)
owner: finance
description: Order value after refunds, without delivery fees
```

```yaml
# reports/monthly_revenue.yml
name: monthly_revenue
metrics: [revenue, order_count, average_order_value]
group_by: region
period: previous_month
format: [pdf, csv]
schedule: "0 8 1 * *"
timezone: Europe/London
send_to: [finance-team]
checks:
  - no_missing: order_id
  - no_duplicates: order_id
  - latest_day: end_of_period
```

## Planned commands

```bash
reportregent connect            # test the login and list what it can see
reportregent learn              # study the warehouse and create questions
reportregent check              # compare old and new definitions
reportregent run <report>       # run and deliver a report now
reportregent why <report>       # explain a changed number
reportregent correct            # find wrong reports and prepare new versions
```

## Layout

| Path | Purpose |
|---|---|
| `src/reportregent/` | connect, learn, build, check, deliver, track, web app and CLI |
| `examples/brightcart/` | Made-up shop data and reports for the demo |
| `tests/` | Unit tests, per-warehouse tests and changes with known causes |
| `docs/` | [Architecture](docs/architecture.md) and design records |

## Licence

Apache 2.0. See [LICENSE](LICENSE).

ReportRegent™ and AI Runs on Data™ are trademarks of Rakesh Chaudhary.
