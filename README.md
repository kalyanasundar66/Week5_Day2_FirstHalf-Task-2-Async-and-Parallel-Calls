
# Async and Parallel LLM Calls

## Week 5 – Day 2 – First Half – Task 2

An asynchronous Python application that demonstrates how to execute multiple Large Language Model (LLM) API requests sequentially and concurrently using Python's `asyncio` and OpenAI's `AsyncOpenAI` client.

The project compares sequential and parallel execution performance, controls concurrent API requests using `asyncio.Semaphore`, handles individual request failures without losing successful results, and displays execution progress using `tqdm.asyncio`.

---

## 1. Project Objectives

The main objectives of this project are:

- Implement asynchronous LLM API calls using `AsyncOpenAI`.
- Create an asynchronous `async def ask(q)` function.
- Execute 10 questions sequentially.
- Execute the same 10 questions concurrently using `asyncio.gather()`.
- Compare sequential and parallel execution times.
- Limit concurrent API requests using `asyncio.Semaphore(3)`.
- Handle individual request failures using `return_exceptions=True`.
- Preserve successful results when another request fails.
- Display a results table containing question, status, and execution time.
- Implement a progress bar using `tqdm.asyncio`.

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| AsyncOpenAI | Asynchronous LLM API client |
| asyncio | Asynchronous programming |
| asyncio.gather() | Concurrent task execution |
| asyncio.Semaphore | Concurrency control |
| python-dotenv | Environment variable management |
| tqdm | Progress bar |
| pytest | Automated testing |
| pytest-asyncio | Asynchronous testing |
| Groq API | LLM API provider |

---

## 3. Project Structure

```text
Async and Parallel Calls/
│
├── src/
│   ├── __init__.py
│   ├── async_client.py
│   ├── benchmark.py
│   ├── report.py
│   └── progress_benchmark.py
│
├── tests/
│   ├── __init__.py
│   ├── test_async_client.py
│   └── test_benchmark.py
│
├── examples/
│   ├── async_demo.py
│   └── progress_demo.py
│
├── logs/
│   └── .gitkeep
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── pytest.ini
└── README.md
```

**Configuration files:**

- `.env`: Local API credentials and application configuration. Not committed to Git.
- `.env.example`: Safe configuration template containing placeholder credentials.
- `.gitignore`: Prevents sensitive and unnecessary files from being committed.

---

## 4. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/kalyanasundar66/Week5_Day2_FirstHalf-Task-2-Async-and-Parallel-Calls.git
```

Navigate to the project directory:

```bash
cd Week5_Day2_FirstHalf-Task-2-Async-and-Parallel-Calls
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key_here

OPENAI_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=openai/gpt-oss-120b

MAX_CONCURRENCY=3
REQUEST_TIMEOUT=60
RATE_LIMIT_COOLDOWN=65
```

Replace `your_groq_api_key_here` with your actual Groq API key.

**Security:**

- Never upload `.env` to GitHub.
- Never expose your actual API key.
- Use `.env.example` as a configuration template.
- Keep credentials in environment variables.

---

## 5. Implementation

### Task 1: Asynchronous LLM Client

File: `src/async_client.py`

Implemented an asynchronous LLM client using `AsyncOpenAI`.

Main functionality:

- Initializes the asynchronous API client.
- Implements `async def ask(q)`.
- Sends prompts asynchronously to the LLM.
- Validates empty and whitespace-only questions.
- Reads model and timeout settings from environment variables.
- Provides a function to close the API client.

Implementation example:

```python
async def ask(q):
    response = await client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": q}
        ]
    )

    return response.choices[0].message.content
```

### Task 2: Sequential Execution

File: `src/benchmark.py`

Sequential execution processes questions one after another.

Implementation:

```python
async def run_sequential(questions=QUESTIONS):

    start_time = time.perf_counter()

    results = []

    for question in questions:
        result = await run_single(question)
        results.append(result)

    total_time = time.perf_counter() - start_time

    return results, total_time
```

Each API request completes before the next request begins.

### Task 3: Parallel Execution

Parallel execution uses `asyncio.gather()` to run multiple asynchronous requests concurrently.

Implementation:

```python
gathered_results = await asyncio.gather(
    *tasks,
    return_exceptions=True
)
```

Using `return_exceptions=True` allows the application to collect individual failures without immediately stopping other requests.

### Task 4: Concurrency Control

The project uses `asyncio.Semaphore(3)` to limit concurrent requests.

Implementation:

```python
semaphore = asyncio.Semaphore(max_concurrency)

async def limited_request(question):
    async with semaphore:
        return await run_single(question)
```

The semaphore ensures that no more than three requests execute concurrently when the configured concurrency is three.

The maximum concurrency is configurable through `.env`.

```env
MAX_CONCURRENCY=3
```

### Task 5: Partial Failure Handling

Each request is executed independently.

The application records:

- Question
- Request status
- Execution time
- Answer
- Error message, if applicable

Successful requests are retained even when another request fails.

Example:

```text
Question 1    SUCCESS
Question 2    FAILED
Question 3    SUCCESS
```

The application handles both individual API failures and unexpected task-level failures.

### Task 6: Results Table

File: `src/report.py`

The application displays:

- Question
- Status
- Execution time
- Error information for failed requests

Example:

```text
==========================================================
Question                                            Status       Time
----------------------------------------------------------
What is artificial intelligence?                    SUCCESS      0.85
Explain machine learning in simple terms.           SUCCESS      0.92
What is deep learning?                              SUCCESS      0.76
==========================================================
```

### Task 7: Progress Bar (Bonus Challenge)

File: `src/progress_benchmark.py`

The bonus implementation uses `tqdm.asyncio` to display progress while executing concurrent requests.

Implementation:

```python
results = await tqdm.gather(
    *tasks,
    total=len(tasks),
    desc="Processing Questions"
)
```

The progress bar displays completed requests during asynchronous execution.

---

## 6. Running the Application

### Sequential and Parallel Benchmark

Run:

```bash
python -m examples.async_demo
```

The application:

1. Executes 10 questions sequentially.
2. Waits for the configured cooldown period.
3. Executes 10 questions concurrently.
4. Limits concurrency to the configured maximum.
5. Displays sequential execution results.
6. Displays parallel execution results.
7. Compares total execution times.

### Progress Bar Demo

Run:

```bash
python -m examples.progress_demo
```

This executes the questions concurrently and displays a progress bar.

**API note:** Both examples require a valid API key and available provider quota. The cooldown setting adds a configurable delay; it does not guarantee that provider rate limits or daily quotas will reset.

---

## 7. Benchmark Results

The following results were recorded during a successful benchmark execution.

| Metric | Sequential | Parallel |
|---|---:|---:|
| Total questions | 10 | 10 |
| Successful requests | 10 | 10 |
| Failed requests | 0 | 0 |
| Execution time | 8.71 sec | 2.94 sec |

### Performance Comparison

| Metric | Result |
|---|---:|
| Sequential execution | 8.71 seconds |
| Parallel execution | 2.94 seconds |
| Speedup | 2.96x |
| Time improvement | 66.20% |

### Speedup Calculation

```text
Speedup = Sequential Time / Parallel Time

        = 8.71 / 2.94

        = 2.96x
```

### Time Improvement Calculation

```text
Improvement =
((Sequential Time - Parallel Time)
 / Sequential Time) * 100

= ((8.71 - 2.94) / 8.71) * 100

= 66.20%
```

**Observation:**

Parallel execution was approximately 2.96 times faster than sequential execution in this benchmark.

Actual execution times may vary depending on API response time, network conditions, provider load, and rate limits.

---

## 8. Automated Testing

The project uses `pytest` and `pytest-asyncio` for automated testing.

Run all tests:

```bash
python -m pytest -v
```

### Test Cases

| Test | Description |
|---|---|
| test_async_client_import | Verifies asynchronous client import |
| test_empty_question | Checks empty-question validation |
| test_whitespace_question | Checks whitespace validation |
| test_sequential_execution | Tests sequential execution |
| test_parallel_execution | Tests parallel execution |
| test_partial_failure | Tests API failure handling |
| test_concurrency_limit | Verifies maximum concurrency |
| test_invalid_concurrency | Checks invalid concurrency configuration |
| test_progress_bar_execution | Tests progress-bar execution |
| test_progress_bar_invalid_concurrency | Checks progress-bar concurrency validation |
| test_unexpected_task_failure_does_not_lose_results | Tests unexpected task failure handling |

### Latest Test Execution

```text
collected 11 items

tests/test_async_client.py::test_async_client_import PASSED
tests/test_async_client.py::test_empty_question PASSED
tests/test_async_client.py::test_whitespace_question PASSED

tests/test_benchmark.py::test_sequential_execution PASSED
tests/test_benchmark.py::test_parallel_execution PASSED
tests/test_benchmark.py::test_partial_failure PASSED
tests/test_benchmark.py::test_concurrency_limit PASSED
tests/test_benchmark.py::test_invalid_concurrency PASSED
tests/test_benchmark.py::test_progress_bar_execution PASSED
tests/test_benchmark.py::test_progress_bar_invalid_concurrency PASSED
tests/test_benchmark.py::test_unexpected_task_failure_does_not_lose_results PASSED

========================
11 passed in 3.25s
========================
```

**Test status: 11 passed, 0 failed.**

The tests use mocked asynchronous requests where appropriate, avoiding unnecessary real API calls.

---

## 9. Key Python Concepts Learned

### Async and Await

`async` defines a coroutine, while `await` suspends execution until an asynchronous operation completes.

### asyncio.gather()

Allows multiple asynchronous operations to execute concurrently.

### asyncio.Semaphore()

Controls the maximum number of concurrent operations.

### return_exceptions=True

Allows individual task exceptions to be returned as results instead of immediately propagating and stopping the entire gather operation.

### time.perf_counter()

Measures elapsed execution time with high precision.

### tqdm.asyncio

Displays progress while asynchronous tasks are running.

---

## 10. Challenges and Solutions

| Challenge | Solution |
|---|---|
| Sequential execution was slow | Implemented concurrent execution |
| Too many simultaneous requests | Added asyncio.Semaphore |
| One API call failed | Used return_exceptions=True and individual error handling |
| Unexpected task-level exception | Added independent failure handling and automated test |
| Measuring execution performance | Used time.perf_counter() |
| Monitoring asynchronous execution | Integrated tqdm.asyncio |
| API rate limits | Added configurable cooldown and concurrency settings |
| Verifying progress-bar behaviour | Added automated progress-bar tests |

---

## 11. Security and Best Practices

- Store API keys in `.env`.
- Add `.env` to `.gitignore`.
- Never commit API credentials to GitHub.
- Use `.env.example` for placeholder configuration.
- Use a semaphore to control concurrent requests.
- Handle individual API failures.
- Close the asynchronous client after execution.
- Use automated tests to validate application behaviour.
- Respect API provider rate limits and usage quotas.

---

## 12. Future Improvements

Potential enhancements include:

- Add exponential backoff and retry handling.
- Implement request logging and monitoring.
- Add configurable request batching.
- Compare multiple LLM providers.
- Add response quality evaluation.
- Export benchmark results to CSV.
- Add request cancellation and timeout reporting.

---

## 13. Conclusion

This project demonstrates how asynchronous programming can improve the performance of LLM-powered applications.

By using `AsyncOpenAI`, Python's `asyncio`, `asyncio.gather()`, and `asyncio.Semaphore`, the application successfully executes multiple LLM requests concurrently while controlling resource usage.

The benchmark demonstrated a 2.96x speedup and a 66.20% reduction in execution time compared with sequential execution.

The project also demonstrates independent failure handling, progress monitoring, environment-based configuration, and automated testing.

The implementation includes the bonus progress-bar challenge using `tqdm.asyncio`.

---

## Author

**Kalyana Sundar**

GitHub: [@kalyanasundar66](https://github.com/kalyanasundar66)

### Project Repository

[Week5_Day2_FirstHalf-Task-2-Async-and-Parallel-Calls](https://github.com/kalyanasundar66/Week5_Day2_FirstHalf-Task-2-Async-and-Parallel-Calls)

---

**Project:** Week 5 – Day 2 – First Half – Task 2

**Topic:** Async and Parallel Calls

**Status:** Core implementation and bonus challenge completed.

**Automated Tests:** 11 passed, 0 failed.
