
import asyncio
import time

from tqdm.asyncio import tqdm

from src.benchmark import run_single


async def run_parallel_with_progress(
    questions,
    max_concurrency=3
):
    """
    Execute parallel requests with a tqdm progress bar.
    """

    if max_concurrency < 1:
        raise ValueError(
            "Concurrency must be at least 1."
        )

    semaphore = asyncio.Semaphore(max_concurrency)

    async def limited_request(question):

        async with semaphore:
            return await run_single(question)

    start_time = time.perf_counter()

    tasks = [
        limited_request(question)
        for question in questions
    ]

    try:

        results = await tqdm.gather(
            *tasks,
            total=len(tasks),
            desc="Processing Questions"
        )

    except BaseException:

        # Cancel unfinished tasks if interrupted.
        for task in tasks:
            if isinstance(task, asyncio.Task):
                if not task.done():
                    task.cancel()

        raise

    total_time = time.perf_counter() - start_time

    return results, total_time
