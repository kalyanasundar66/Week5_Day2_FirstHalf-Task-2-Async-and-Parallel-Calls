

def print_results_table(results, title):
    """
    Display question, status, execution time and errors.
    """

    print("\n" + "=" * 110)
    print(title)
    print("=" * 110)

    print(
        f"{'Question':<57}"
        f"{'Status':<15}"
        f"{'Time (s)':>12}"
    )

    print("-" * 110)

    for result in results:

        question = result["question"]

        if len(question) > 54:
            question = question[:51] + "..."

        status = result["status"]
        execution_time = result["time"]

        print(
            f"{question:<57}"
            f"{status:<15}"
            f"{execution_time:>12.2f}"
        )

        if status == "FAILED":
            print(f"    Error: {result.get('error', 'Unknown error')}")

    print("=" * 110)


def print_comparison(sequential_time, parallel_time):

    print("\n" + "=" * 60)
    print("PERFORMANCE COMPARISON")
    print("=" * 60)

    print(f"Sequential execution : {sequential_time:.2f} seconds")
    print(f"Parallel execution   : {parallel_time:.2f} seconds")

    if parallel_time > 0:
        print(f"Speedup              : {sequential_time / parallel_time:.2f}x")

    if sequential_time > 0:
        improvement = (
            (sequential_time - parallel_time) / sequential_time
        ) * 100

        print(f"Time improvement     : {improvement:.2f}%")

    print("=" * 60)


def print_comparison(sequential_time, parallel_time):
    """
    Compare sequential and parallel execution.
    """

    print("\n" + "=" * 60)
    print("PERFORMANCE COMPARISON")
    print("=" * 60)

    print(
        f"Sequential execution : "
        f"{sequential_time:.2f} seconds"
    )

    print(
        f"Parallel execution   : "
        f"{parallel_time:.2f} seconds"
    )

    if parallel_time > 0:

        speedup = sequential_time / parallel_time

        print(
            f"Speedup              : "
            f"{speedup:.2f}x"
        )

    if sequential_time > 0:

        improvement = (
            (sequential_time - parallel_time)
            / sequential_time
        ) * 100

        print(
            f"Time improvement     : "
            f"{improvement:.2f}%"
        )

    print("=" * 60)
