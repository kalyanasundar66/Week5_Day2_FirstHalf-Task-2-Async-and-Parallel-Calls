
import asyncio
import time
import os

from src.async_client import ask


# 10 sample questions
QUESTIONS = [
    "What is artificial intelligence?",
    "Explain machine learning in simple terms.",
    "What is deep learning?",
    "Explain natural language processing.",
    "What is a large language model?",
    "Explain retrieval augmented generation.",
    "What is prompt engineering?",
    "Explain Python async and await.",
    "What is an API rate limit?",
    "Explain the benefits of parallel processing."
]


async def run_single(question):
    """
    Execute one question and measure its response time.
    """

    start_time = time.perf_counter()

    try:
        answer = await ask(question)

        execution_time = time.perf_counter() - start_time

        return {
            "question": question,
            "status": "SUCCESS",
            "time": execution_time,
            "answer": answer
        }

    except Exception as error:

        execution_time = time.perf_counter() - start_time

        return {
            "question": question,
            "status": "FAILED",
            "time": execution_time,
            "answer": "",
            "error": str(error)
        }


async def run_sequential(questions=QUESTIONS):
    """
    Execute questions one after another.
    """

    print("\nStarting sequential execution...")

    start_time = time.perf_counter()

    results = []

    for question in questions:

        result = await run_single(question)

        results.append(result)

    total_time = time.perf_counter() - start_time

    return results, total_time


async def run_parallel(
    questions=QUESTIONS,
    max_concurrency=3
):
    """
    Execute questions concurrently.

    Semaphore limits active API requests.

    return_exceptions=True ensures one unexpected
    task failure does not cancel other tasks.
    """

    if max_concurrency < 1:
        raise ValueError(
            "Concurrency must be at least 1."
        )

    print(
        f"\nStarting parallel execution "
        f"(limit: {max_concurrency})..."
    )

    semaphore = asyncio.Semaphore(max_concurrency)

    async def limited_request(question):
        """
        Execute one request under the semaphore
        and measure its execution time.
        """

        start_time = time.perf_counter()

        try:

            async with semaphore:

                result = await run_single(question)

                return result

        except Exception as error:

            execution_time = (
                time.perf_counter() - start_time
            )

            return {
                "question": question,
                "status": "FAILED",
                "time": execution_time,
                "answer": "",
                "error": str(error)
            }

    start_time = time.perf_counter()

    tasks = [
        limited_request(question)
        for question in questions
    ]

    gathered_results = await asyncio.gather(
        *tasks,
        return_exceptions=True
    )

    results = []

    for question, result in zip(
        questions,
        gathered_results
    ):

        if isinstance(result, BaseException):

            # Handles unexpected task-level exceptions.
            # A cancelled task may not have a normal
            # completion duration available here.
            results.append({
                "question": question,
                "status": "FAILED",
                "time": 0.0,
                "answer": "",
                "error": str(result)
            })

        else:

            results.append(result)

    total_time = time.perf_counter() - start_time

    return results, total_time



async def run_benchmark():
    """
    Execute sequential and parallel benchmarks
    using environment-based configuration.
    """

    # Read configuration from environment
    max_concurrency = int(
        os.getenv("MAX_CONCURRENCY", "3")
    )

    cooldown = int(
        os.getenv("RATE_LIMIT_COOLDOWN", "65")
    )

    if max_concurrency < 1:
        raise ValueError(
            "MAX_CONCURRENCY must be at least 1."
        )

    if cooldown < 0:
        raise ValueError(
            "RATE_LIMIT_COOLDOWN cannot be negative."
        )

    # Step 1: Sequential execution
    sequential_results, sequential_time = (
        await run_sequential()
    )

    # Cooldown to reduce API rate-limit conflicts
    if cooldown > 0:

        print(
            f"\nWaiting {cooldown} seconds for the API "
            "rate-limit window to reset..."
        )

        await asyncio.sleep(cooldown)

    # Step 2: Parallel execution
    parallel_results, parallel_time = (
        await run_parallel(
            max_concurrency=max_concurrency
        )
    )

    return {
        "sequential_results": sequential_results,
        "parallel_results": parallel_results,
        "sequential_time": sequential_time,
        "parallel_time": parallel_time
    }
