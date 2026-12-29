# Async and Parallel LLM Calls

## Project Overview

This project demonstrates how to make asynchronous and parallel Large Language Model (LLM) API calls using Python's `asyncio` library and the OpenAI-compatible API.

The project compares sequential and parallel execution to measure performance improvements when processing multiple LLM requests.

It also demonstrates concurrency control, asynchronous progress tracking, execution-time measurement, and error handling.

## Objectives

- Implement asynchronous LLM API calls using `AsyncOpenAI`.
- Execute multiple LLM requests sequentially and in parallel.
- Control concurrent API requests using `asyncio.Semaphore`.
- Measure execution time for sequential and parallel processing.
- Compare performance and calculate speedup.
- Display real-time progress using `tqdm`.
- Handle API errors and failed requests.
- Test asynchronous functionality using `pytest` and `pytest-asyncio`.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| asyncio | Asynchronous programming |
| OpenAI Python SDK | LLM API integration |
| Groq API | LLM inference provider |
| python-dotenv | Environment variable management |
| tqdm | Progress bar |
| pytest | Unit testing |
| pytest-asyncio | Asynchronous testing |

## Project Structure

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
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd "Async and Parallel Calls"
```

Alternatively, open the existing project folder in VS Code.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=openai/gpt-oss-120b
MAX_CONCURRENCY=3
REQUEST_TIMEOUT=60
```

Replace `your_groq_api_key` with your actual Groq API key.

**Security:** Never commit your `.env` file or expose your API key publicly.

### 5. Verify the API key

```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API key loaded:', bool(os.getenv('GROQ_API_KEY')))"
```

Expected output:

```text
API key loaded: True
```

## Implementation

### 1. Asynchronous LLM Client

File: `src/async_client.py`

The asynchronous client uses `AsyncOpenAI` to communicate with the Groq API.

Main functionality:

- Initialize an asynchronous API client.
- Load API configuration from `.env`.
- Send LLM requests asynchronously.
- Return generated responses.
- Close the API client after execution.

### 2. Sequential and Parallel Benchmark

File: `src/benchmark.py`

The benchmark processes 10 questions using two execution methods.

**Sequential execution**

Each request completes before the next request starts.

**Parallel execution**

Multiple requests execute concurrently using `asyncio.gather()`.

An `asyncio.Semaphore` controls the maximum number of simultaneous requests.

```python
semaphore = asyncio.Semaphore(max_concurrency)
```

The benchmark also includes a 65-second cooldown between sequential and parallel execution to reduce the chance of hitting the API requests-per-minute limit.

### 3. Performance Reporting

File: `src/report.py`

The reporting module displays:

- Individual questions.
- Request status.
- Individual execution time.
- Total sequential execution time.
- Total parallel execution time.
- Speedup.
- Percentage time improvement.

### 4. Progress Bar Implementation

File: `src/progress_benchmark.py`

This module uses `tqdm.asyncio` to display the progress of parallel API requests.

It provides:

- Real-time progress tracking.
- Asynchronous task execution.
- Concurrency control.
- Execution-time measurement.

## Running the Project

### Run the main benchmark

```bash
python -m examples.async_demo
```

This executes the sequential and parallel benchmarks and displays the performance comparison.

### Run the progress bar demonstration

```bash
python -m examples.progress_demo
```

This executes parallel requests with a real-time progress bar.

### Run unit tests

```bash
python -m pytest -v
```

## Benchmark Questions

The project processes the following 10 questions:

1. What is artificial intelligence?
2. Explain machine learning in simple terms.
3. What is deep learning?
4. Explain natural language processing.
5. What is a large language model?
6. Explain retrieval augmented generation.
7. What is prompt engineering?
8. Explain Python async and await.
9. What is an API rate limit?
10. Explain the benefits of parallel processing.

## Actual Benchmark Results

The following results were obtained from the successful benchmark execution using the Groq API.

### Sequential Execution

| Metric | Result |
|---|---:|
| Total questions | 10 |
| Successful requests | 10 |
| Failed requests | 0 |
| Total execution time | 8.52 seconds |

### Parallel Execution

| Metric | Result |
|---|---:|
| Total questions | 10 |
| Successful requests | 10 |
| Failed requests | 0 |
| Maximum concurrency | 3 |
| Total execution time | 3.11 seconds |

### Performance Comparison

| Metric | Result |
|---|---:|
| Sequential execution | 8.52 seconds |
| Parallel execution | 3.11 seconds |
| Speedup | 2.74× |
| Time improvement | 63.46% |

### Performance Calculation

**Speedup formula:**

```text
Speedup = Sequential Execution Time / Parallel Execution Time
```

Calculation:

```text
Speedup = 8.52 / 3.11
        = 2.74x
```

**Time improvement formula:**

```text
Time Improvement (%) =
((Sequential Time - Parallel Time) / Sequential Time) * 100
```

Calculation:

```text
Time Improvement =
((8.52 - 3.11) / 8.52) * 100

= 63.46%
```

### Result Interpretation

Parallel execution completed the same 10 LLM requests in 3.11 seconds, compared with 8.52 seconds for sequential execution.

This represents approximately 2.74 times faster execution and a 63.46% reduction in total processing time.

All 10 requests succeeded in both execution modes.

## Unit Testing

The project includes tests for asynchronous API client validation and benchmark functionality.

Test command:

```bash
python -m pytest -v
```

Test coverage includes:

- AsyncOpenAI client import.
- Empty question validation.
- Whitespace-only question validation.
- Sequential request execution.
- Parallel request execution.
- Handling partial request failures.
- Maximum concurrency validation.
- Invalid concurrency handling.

**Test result:**

```text
8 passed
```

All 8 unit tests passed successfully.

## Key Concepts Learned

### Asynchronous Programming

Asynchronous programming allows a program to perform other tasks while waiting for operations such as API responses.

### async and await

- `async def` defines an asynchronous function.
- `await` waits for an asynchronous operation without blocking the event loop.

### asyncio.gather()

Executes multiple asynchronous tasks concurrently and collects their results.

### asyncio.Semaphore

Limits the number of concurrent tasks to avoid sending too many requests simultaneously.

### Performance Benchmarking

Measures and compares the execution time of different approaches to determine performance improvements.

### Progress Tracking

The `tqdm` library provides a visual progress bar while asynchronous requests are being processed.

## Challenges and Solutions

| Challenge | Solution |
|---|---|
| API key configuration | Used python-dotenv and `.env` |
| API rate limits (HTTP 429) | Added a 65-second cooldown between benchmark runs |
| Long SDK retry delays | Configured `max_retries=0` |
| Concurrent request control | Implemented `asyncio.Semaphore` |
| Measuring execution performance | Used Python's `time` module |
| Asynchronous testing | Used pytest and pytest-asyncio |

## Conclusion

This project successfully demonstrates asynchronous and parallel LLM API execution using Python.

The benchmark showed that parallel execution processed 10 questions in 3.11 seconds, compared with 8.52 seconds for sequential execution.

The measured results demonstrated a 2.74× speedup and a 63.46% reduction in execution time.

The project also provided practical experience with asynchronous programming, concurrency management, API integration, performance benchmarking, error handling, and automated testing.

## Author

**Kalyana Sundar**

GitHub: https://github.com/kalyanasundar66

## License

This project is intended for educational and learning purposes.