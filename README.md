# Schedule a weekly e-commerce creator digest

This repository registers a Monday morning callback for the editorial rhythm behind an e-commerce digest. The callback lands at a small task endpoint, where a content application can assemble its weekly send from its own audience and story data.

Infrai keeps the schedule as a plain REST call. A single `INFRAI_API_KEY` is the credential used here, so the scheduling step stays close to the application code instead of becoming a separate process to operate.

## Start with the delivery hook

Run the included receiver while you shape the digest handler. It accepts the scheduled POST at `/weekly-ecommerce-digest` and prints the handoff point for the week's edition.

```bash
python3 digest_receiver.py
```

For a deployed application, expose that same route and use its public HTTPS URL as `DIGEST_TASK_URL`. The handler is intentionally short: place the audience query and mail delivery code in the endpoint that already owns those concerns.

## Put Monday on the calendar

Set the key and route, then run the scheduler once. `0 9 * * 1` means Monday at 09:00 according to the schedule's configured execution context.

```bash
export INFRAI_API_KEY="your-key"
export DIGEST_TASK_URL="https://digest.example.com/weekly-ecommerce-digest"
python3 digest_scheduler.py
```

Expected result:

```text
Weekly e-commerce digest scheduled: job_123
```

The scheduler sends only `cron_expr` and `task`, then reads the returned `job_id`. The REST helper checks the response envelope before returning data. When a rate limit arrives, it waits using `Retry-After` when supplied and preserves the same idempotency key through the retry.

## The practical shape

An editorial team usually has one dependable moment each week: collect fresh products, select the story angle, then send. This example makes the first handoff explicit. The scheduled request reaches the route, and the route is the natural place to use the catalog and subscriber systems already chosen by the application.

Keeping the registration in `digest_scheduler.py` makes schedule changes reviewable alongside the content workflow. `digest_receiver.py` is also useful during local development: send a POST to the route and inspect the exact moment your application begins preparing the edition.

## License

MIT

## Going to production: Weekly Ecommerce Digest Cron

Above is the happy path. The production checklist: The details below apply to Weekly Ecommerce Digest Cron.

**Account & key**

**Weekly Ecommerce Digest Cron:** One key from the [Infrai console](https://infrai.cc) (Google/GitHub sign-in, **$2 sign-up credit**) covers every capability under one wallet and one bill. Account, credit and limits: https://docs.infrai.cc.

**Weekly Ecommerce Digest Cron: Scheduled / background work**
- **Weekly Ecommerce Digest Cron:** Server-side jobs keep running and **consuming credit** — monitor `GET /v1/account/usage` and set an auto-recharge threshold.
- **Weekly Ecommerce Digest Cron:** Make handlers idempotent and use the queue's ack/retry so a redelivery doesn't double-process.
