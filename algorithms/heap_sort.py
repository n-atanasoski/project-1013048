import time

def heap_sort(array: list):
    # performance stats
    comparisons = 0
    swaps = 0
    iterations = 0
    start_time = time.perf_counter()

    # visualization history
    steps = []
    sorted_indexes = []

    n = len(array)

    def heapify(heap_size, root, iteration):
        nonlocal comparisons, swaps

        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2

            if left < heap_size:
                comparisons += 1
                steps.append({"array": array.copy(), "iteration": iteration, "comparing": [largest, left], "operation": "comparison", "sorted": sorted_indexes.copy()})

                if array[left] > array[largest]:
                    largest = left

            if right < heap_size:
                comparisons += 1
                steps.append({"array": array.copy(), "iteration": iteration, "comparing": [largest, right], "operation": "comparison", "sorted": sorted_indexes.copy()})

                if array[right] > array[largest]:
                    largest = right

            if largest == root:
                break

            temp = array[root]
            array[root] = array[largest]
            array[largest] = temp

            swaps += 1
            steps.append({"array": array.copy(), "iteration": iteration, "comparing": [root, largest], "operation": "swap", "sorted": sorted_indexes.copy()})

            root = largest

    #Max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i, 0)

    #Extract elements from max heap
    for i in range(n - 1, 0, -1):
        temp = array[0]
        array[0] = array[i]
        array[i] = temp

        swaps += 1
        sorted_indexes.append(i)
        iterations += 1

        steps.append({"array": array.copy(), "iteration": iterations, "comparing": [0, i], "operation": "swap", "sorted": sorted_indexes.copy()})

        heapify(i, 0, iterations)

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    if n > 0:
        sorted_indexes.append(0)

    sorted_indexes.sort()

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

        sorted_array, steps, statistics = heap_sort(new_array)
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
