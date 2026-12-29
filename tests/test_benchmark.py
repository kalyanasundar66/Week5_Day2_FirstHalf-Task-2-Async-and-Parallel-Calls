
import asyncio
import pytest

import src.benchmark as benchmark


@pytest.fixture
def mock_ask(monkeypatch):
    """
    Mock the LLM API to avoid real API calls.
    """

    async def fake_ask(question):

        await asyncio.sleep(0.05)

        if question == "Fail":
            raise RuntimeError("Simulated API failure")

        return f"Answer: {question}"

    monkeypatch.setattr(benchmark, "ask", fake_ask)


@pytest.mark.asyncio
async def test_sequential_execution(mock_ask):

    questions = ["Question 1", "Question 2"]

    results, total_time = await benchmark.run_sequential(
        questions
    )

    assert len(results) == 2
    assert all(
        result["status"] == "SUCCESS"
        for result in results
    )
    assert total_time > 0


@pytest.mark.asyncio
async def test_parallel_execution(mock_ask):

    questions = [
        "Question 1",
        "Question 2",
        "Question 3"
    ]

    results, total_time = await benchmark.run_parallel(
        questions,
        max_concurrency=3
    )

    assert len(results) == 3
    assert all(
        result["status"] == "SUCCESS"
        for result in results
    )
    assert total_time > 0


@pytest.mark.asyncio
async def test_partial_failure(mock_ask):

    questions = [
        "Question 1",
        "Fail",
        "Question 3"
    ]

    results, _ = await benchmark.run_parallel(
        questions,
        max_concurrency=3
    )

    assert len(results) == 3

    assert results[0]["status"] == "SUCCESS"
    assert results[1]["status"] == "FAILED"
    assert results[2]["status"] == "SUCCESS"


@pytest.mark.asyncio
async def test_concurrency_limit(monkeypatch):

    active_calls = 0
    maximum_active = 0

    async def tracking_ask(question):

        nonlocal active_calls, maximum_active

        active_calls += 1

        maximum_active = max(
            maximum_active,
            active_calls
        )

        try:
            await asyncio.sleep(0.05)
            return "Success"

        finally:
            active_calls -= 1

    monkeypatch.setattr(
        benchmark,
        "ask",
        tracking_ask
    )

    questions = [
        f"Question {i}"
        for i in range(10)
    ]

    results, _ = await benchmark.run_parallel(
        questions,
        max_concurrency=3
    )

    assert len(results) == 10
    assert maximum_active == 3
    assert maximum_active <= 3


@pytest.mark.asyncio
async def test_invalid_concurrency(mock_ask):

    with pytest.raises(ValueError):

        await benchmark.run_parallel(
            ["Question 1"],
            max_concurrency=0
        )
        

@pytest.mark.asyncio
async def test_progress_bar_execution(mock_ask):
    from src.progress_benchmark import run_parallel_with_progress

    questions = [
        "Question 1",
        "Question 2",
        "Question 3"
    ]

    results, total_time = await run_parallel_with_progress(
        questions,
        max_concurrency=3
    )

    assert len(results) == 3
    assert all(
        result["status"] == "SUCCESS"
        for result in results
    )
    assert total_time > 0


@pytest.mark.asyncio
async def test_progress_bar_invalid_concurrency():
    from src.progress_benchmark import run_parallel_with_progress

    with pytest.raises(ValueError):
        await run_parallel_with_progress(
            ["Question 1"],
            max_concurrency=0
        )


@pytest.mark.asyncio
async def test_unexpected_task_failure_does_not_lose_results(
    monkeypatch
):
    async def fake_run_single(question):
        if question == "Unexpected failure":
            raise RuntimeError("Unexpected task error")

        return {
            "question": question,
            "status": "SUCCESS",
            "time": 0.05,
            "answer": f"Answer: {question}"
        }

    monkeypatch.setattr(
        benchmark,
        "run_single",
        fake_run_single
    )

    questions = [
        "Question 1",
        "Unexpected failure",
        "Question 3"
    ]

    results, total_time = await benchmark.run_parallel(
        questions,
        max_concurrency=3
    )

    assert len(results) == 3
    assert results[0]["status"] == "SUCCESS"
    assert results[1]["status"] == "FAILED"
    assert results[2]["status"] == "SUCCESS"

    assert "Unexpected task error" in results[1]["error"]
    assert total_time > 0

