from __future__ import annotations

import asyncio
import os
from typing import Sequence

from temporalio import worker, workflow


@workflow.defn
class SourcingWorkflow:
    """Temporal workflow orchestrating intake → retrieval → ranking."""

    @workflow.run
    async def run(self, job_id: str) -> str:
        # Placeholder: call activities to trigger retrieval + ranking services.
        await workflow.sleep(1)
        return f"workflow-complete:{job_id}"


async def main(task_queue: str = "sourcing-task-queue", workflows: Sequence[type] | None = None):
    workflows = workflows or [SourcingWorkflow]
    client = await worker.connect_client(
        target_host=os.environ.get("TEMPORAL_TARGET", "localhost:7233")
    )
    worker_instance = worker.Worker(
        client,
        task_queue=task_queue,
        workflows=workflows,
    )
    print("Starting Temporal worker...")
    await worker_instance.run()


if __name__ == "__main__":
    asyncio.run(main())
