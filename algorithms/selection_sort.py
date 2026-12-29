import time

def selection_sort(array: list):
    # performance stats
    comparisons = 0
    swaps = 0
    iterations = 0
    start_time = time.perf_counter()

    # visualization history
    steps = []
    sorted_indexes = []

    n = len(array)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            comparisons += 1
            steps.append({"array": array.copy(), "iteration": i + 1, "comparing": [min_index, j], "operation": "comparison", "sorted": sorted_indexes.copy()})

            if array[j] < array[min_index]:
                min_index = j

        if min_index != i:
            temp = array[i]
            array[i] = array[min_index]
            array[min_index] = temp

            swaps += 1
            steps.append({"array": array.copy(), "iteration": i + 1, "comparing": [i, min_index], "operation": "swap", "sorted": sorted_indexes.copy()})

        iterations += 1
        sorted_indexes.append(i)

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    if n > 0:
        sorted_indexes.append(n - 1)

    steps.append({"array": array.copy(), "iteration": iterations, "comparing": [], "operation": "complete", "sorted": sorted_indexes.copy()})

    statistics = {"execution_time": execution_time, "iterations": iterations, "comparisons": comparisons, "swaps": swaps, "sorted": sorted_indexes.copy()}

    return array, steps, statistics


if __name__ == "__main__": #Test
    from utils import array_generator

    try:
        print("\n")
        number = int(input("SIZE OF AN ARRAY: "))
        new_array = array_generator.create_array(number)
        new_array = array_generator.shuffle_array(new_array)
        print(f"THE UNSORTED ARRAY IS: {new_array}")

        sorted_array, steps, statistics = selection_sort(new_array)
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
