import random
import time
import matplotlib.pyplot as plt

# =====================================================
# Randomized Quicksort
# =====================================================

def randomized_quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = random.choice(arr)

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return randomized_quicksort(left) + middle + randomized_quicksort(right)


# =====================================================
# Deterministic Quicksort
# First element pivot
# =====================================================

def deterministic_quicksort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]

    return deterministic_quicksort(left) + [pivot] + deterministic_quicksort(right)


# =====================================================
# Benchmark Function
# =====================================================

def benchmark(sort_function, data):

    start = time.perf_counter()

    sort_function(data.copy())

    end = time.perf_counter()

    return end - start


# =====================================================
# Generate Test Data
# =====================================================

sizes = [100,200,300,400,500]

random_times=[]
det_random=[]

sorted_random=[]
sorted_det=[]

reverse_random=[]
reverse_det=[]

repeat_random=[]
repeat_det=[]

for n in sizes:

    print(f"Testing size {n}")

    random_array=[random.randint(1,100000) for _ in range(n)]

    sorted_array=sorted(random_array)

    reverse_array=sorted_array[::-1]

    repeated=[random.randint(1,50) for _ in range(n)]

    random_times.append(
        benchmark(randomized_quicksort,random_array)
    )

    det_random.append(
        benchmark(deterministic_quicksort,random_array)
    )

    sorted_random.append(
        benchmark(randomized_quicksort,sorted_array)
    )

    sorted_det.append(
        benchmark(deterministic_quicksort,sorted_array)
    )

    reverse_random.append(
        benchmark(randomized_quicksort,reverse_array)
    )

    reverse_det.append(
        benchmark(deterministic_quicksort,reverse_array)
    )

    repeat_random.append(
        benchmark(randomized_quicksort,repeated)
    )

    repeat_det.append(
        benchmark(deterministic_quicksort,repeated)
    )

# =====================================================
# Plot Function
# =====================================================

def plot_graph(y1,y2,title,file):

    plt.figure(figsize=(9,5))

    plt.plot(
        sizes,
        y1,
        marker='o',
        label="Randomized Quicksort"
    )

    plt.plot(
        sizes,
        y2,
        marker='s',
        label="Deterministic Quicksort"
    )

    plt.xlabel("Input Size")

    plt.ylabel("Execution Time (seconds)")

    plt.title(title)

    plt.legend()

    plt.grid(True)

    plt.savefig(file)

    plt.show()


plot_graph(random_times,
           det_random,
           "Random Arrays",
           "results/random_arrays.png")

plot_graph(sorted_random,
           sorted_det,
           "Sorted Arrays",
           "results/sorted_arrays.png")

plot_graph(reverse_random,
           reverse_det,
           "Reverse Sorted Arrays",
           "results/reverse_arrays.png")

plot_graph(repeat_random,
           repeat_det,
           "Repeated Elements",
           "results/repeated_arrays.png")


print("\nBenchmark Completed.")
