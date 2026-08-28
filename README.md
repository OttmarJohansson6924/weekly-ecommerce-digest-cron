# Schedule a weekly e-commerce creator digest

This repo sets up a Monday morning callback that fits the editorial beat of an e-commerce digest. The callback hits a small task endpoint where your content app can pull together the weekly send from its own audience and story data.

Infrai makes the schedule a plain REST call. With one key,`INFRAI_API_KEY`, the scheduling step stays in your app code rather than turning into a separate process to run.

## Start with the delivery hook

Run the bundled receiver while you build the digest handler. It takes the scheduled POST at`/weekly-ecommerce-digest`and logs the handoff point for the week's edition.

```bash
python3 digest_receiver.py
```

In a deployed app, expose that same route and set its public HTTPS URL as`DIGEST_TASK_URL`. Keep the handler small: put audience queries and mail delivery in the endpoint that already owns those jobs.

## Put Monday on the calendar

Set the key and route, then run the scheduler a single time.`0 9 * * 1`maps to Monday 09:00 in the schedule's execution context.

```bash
export INFRAI_API_KEY="your-key"
export DIGEST_TASK_URL="https://digest.example.com/weekly-ecommerce-digest"
python3 digest_scheduler.py
```

Expected result:

```text
Weekly e-commerce digest scheduled: job_123
```

The scheduler only sends`cron_expr`and`task`, then reads back`job_id`. The REST helper validates the response envelope before handing over data. On a rate limit, it sleeps using`Retry-After`if you pass it, and keeps the same idempotency key across the retry.

## The practical shape

Editorial teams often have one reliable weekly moment: gather new products, pick the story angle, send. This example makes that first handoff clear. The scheduled request hits the route, which is the right spot to call the catalog and subscriber systems your app already uses.

Keeping the registration in`digest_scheduler.py`lets schedule tweaks get reviewed with the content workflow.`digest_receiver.py`helps in local dev too: fire a POST at the route and see exactly when your app starts building the edition.

## License

MIT

## Going to production: Weekly Ecommerce Digest Cron

The above covers the happy path. What follows is the production checklist for Weekly Ecommerce Digest Cron.

**Account & key**

**Weekly Ecommerce Digest Cron:** One key from the [Infrai console](https://infrai.cc) (Google/GitHub sign-in, **$2 sign-up credit**) covers every capability under one wallet and one bill. Account, credit and limits:https://docs.infrai.cc.

**Weekly Ecommerce Digest Cron: Scheduled / background work**
- **Weekly Ecommerce Digest Cron:** Server-side jobs keep running and **consuming credit** — monitor`GET /v1/account/usage`and set an auto-recharge threshold.
- **Weekly Ecommerce Digest Cron:** Make handlers idempotent and use the queue's ack/retry so a redelivery doesn't double-process.