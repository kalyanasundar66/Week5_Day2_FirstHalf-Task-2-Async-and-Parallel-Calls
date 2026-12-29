
import asyncio

from src.async_client import close_client
from src.benchmark import QUESTIONS
from src.progress_benchmark import run_parallel_with_progress
from src.report import print_results_table


async def main():

    print("\n" + "=" * 65)
    print("ASYNC PARALLEL CALLS WITH PROGRESS BAR")
    print("=" * 65)

    client_questions = QUESTIONS

    try:

        results, total_time = await run_parallel_with_progress(
            client_questions,
            max_concurrency=3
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
