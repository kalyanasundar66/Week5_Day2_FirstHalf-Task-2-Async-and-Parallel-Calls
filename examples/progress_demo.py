
import os
import asyncio

from dotenv import load_dotenv

load_dotenv()

from src.async_client import close_client
from src.benchmark import QUESTIONS
from src.progress_benchmark import run_parallel_with_progress
from src.report import print_results_table


async def main():
    """
    Run parallel LLM calls with a progress bar.
    """

    max_concurrency = int(
        os.getenv("MAX_CONCURRENCY", "3")
    )

    print("\n" + "=" * 65)
    print("ASYNC PARALLEL CALLS WITH PROGRESS BAR")
    print("=" * 65)

    print(f"Total questions      : {len(QUESTIONS)}")
    print(f"Maximum concurrency  : {max_concurrency}")

    try:
        results, total_time = await run_parallel_with_progress(
            QUESTIONS,
            max_concurrency=max_concurrency
        )

        print_results_table(
            results,
            "PARALLEL EXECUTION WITH PROGRESS BAR"
        )

        print(
            f"\nTotal execution time: {total_time:.2f} seconds"
        )

    finally:
        await close_client()


if __name__ == "__main__":
    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nExecution interrupted.")

    except Exception as error:
        print(f"\nApplication error: {error}")
