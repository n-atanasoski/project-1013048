import time

def merge_sort(array: list):
    # performance stats
    comparisons = 0
    swaps = 0
    iterations = 0
    start_time = time.perf_counter()

    # visualization history
    steps = []
    sorted_indexes = []

    n = len(array)

    def divide(left, right, depth):
        nonlocal comparisons, swaps, iterations

        if left >= right:
            return

        middle = (left + right) // 2

        divide(left, middle, depth + 1)
        divide(middle + 1, right, depth + 1)

        # Merge the two sorted halves
        left_part = array[left:middle + 1]
        right_part = array[middle + 1:right + 1]

        i = 0
        j = 0
        k = left

        while i < len(left_part) and j < len(right_part):
            comparisons += 1

            steps.append({"array": array.copy(), "iteration": depth + 1, "comparing": [left + i, middle + 1 + j], "operation": "comparison", "sorted": sorted_indexes.copy()})

            if left_part[i] <= right_part[j]:
                array[k] = left_part[i]
                i += 1
            else:
                array[k] = right_part[j]
                j += 1

            steps.append({"array": array.copy(), "iteration": depth + 1, "comparing": [k], "operation": "overwrite", "sorted": sorted_indexes.copy()})

            k += 1
            swaps += 1

        # copy elements from the left half
        while i < len(left_part):
            array[k] = left_part[i]

            steps.append({"array": array.copy(), "iteration": depth + 1, "comparing": [k], "operation": "overwrite", "sorted": sorted_indexes.copy()})

            i += 1
            k += 1
            swaps += 1

        # copy elements from the right half
        while j < len(right_part):
            array[k] = right_part[j]

            steps.append({"array": array.copy(), "iteration": depth + 1, "comparing": [k], "operation": "overwrite", "sorted": sorted_indexes.copy()})

            j += 1
            k += 1
            swaps += 1

        iterations += 1

    divide(0, n - 1, 0)

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    if n > 0:
        sorted_indexes = list(range(n))

    steps.append({"array": array.copy(), "iteration": iterations, "comparing": [], "operation": "complete", "sorted": sorted_indexes.copy()})

    statistics = {"execution_time": execution_time, "iterations": iterations, "comparisons": comparisons, "swaps": swaps, "sorted": sorted_indexes.copy()}

    return array, steps, statistics


if __name__ == "__main__":  # Test
    from utils import array_generator

    try:
        print("\n")
        number = int(input("SIZE OF AN ARRAY: "))
        new_array = array_generator.create_array(number)
        new_array = array_generator.shuffle_array(new_array)
        print(f"THE UNSORTED ARRAY IS: {new_array}")

        sorted_array, steps, statistics = merge_sort(new_array)

        print("\n")
        print(f"THE SORTED ARRAY IS: {sorted_array}")
        print("\n")
        print("--SORTING STEPS--")

        for step in steps:
            print(step)

        print("\n")
        print("--STATS--")

        for key, value in statistics.items():
            if key == "execution_time":
                print(f"{key} : {value * 1000:.2f}ms")
            else:
                print(f"{key} : {value}")

        print("\n")

    except ValueError:
        print("\n")
        print("Please enter a valid integer.")
