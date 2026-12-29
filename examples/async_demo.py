
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()


from src.async_client import close_client
from src.benchmark import run_benchmark, QUESTIONS
from src.report import (
    print_results_table,
    print_comparison
)


async def main():
    """
    Main application entry point.
    """

    print("\n" + "=" * 70)
    print("ASYNC AND PARALLEL LLM CALLS")
    print("=" * 70)

    print(f"Total questions       : {len(QUESTIONS)}")
    print(
    f"Maximum concurrency  : "
    f"{os.getenv('MAX_CONCURRENCY', '3')}"
)

    try:

        # Run sequential and parallel benchmarks
        results = await run_benchmark()

        # Display sequential results
        print_results_table(
            results["sequential_results"],
            "SEQUENTIAL EXECUTION RESULTS"
        )

        # Display parallel results
        print_results_table(
            results["parallel_results"],
            "PARALLEL EXECUTION RESULTS"
        )

        # Display performance comparison
        print_comparison(
            results["sequential_time"],
            results["parallel_time"]
        )

    finally:

        # Close API connection
        await close_client()


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nExecution interrupted by user.")

    except Exception as error:
        print(f"\nApplication error: {error}")
