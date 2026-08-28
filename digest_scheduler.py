"""Register the weekly e-commerce editorial digest trigger."""
import os

from infrai import infrai

WEEKLY_MONDAY_MORNING = "0 9 * * 1"


def schedule_weekly_digest() -> str:
    """Create the Monday schedule and return its Infrai job id."""
    task_url = os.environ["DIGEST_TASK_URL"]
    job = infrai.cron.create(
        cron_expr=WEEKLY_MONDAY_MORNING,
        task=task_url,
    )
    return job["job_id"]


if __name__ == "__main__":
    print(f"Weekly e-commerce digest scheduled: {schedule_weekly_digest()}")
