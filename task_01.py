import random
import time
import matplotlib.pyplot as plt

# Рандомізований quicksort

def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)   
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return randomized_quick_sort(less) + equal + randomized_quick_sort(greater)

# Детермінований quicksort

def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]  
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return deterministic_quick_sort(less) + equal + deterministic_quick_sort(greater)


# Тестування та вимірювання часу 

def test_sorting_algorithms():
    array_sizes = [10000, 50000, 100000, 500000]
    for size in array_sizes:
        arr = [random.randint(0, 100000) for _ in range(size)]  
        start_time = time.time()
        for _ in range(5): 
            randomized_quick_sort(arr.copy())
        randomized_time = (time.time() - start_time) / 5 
        start_time = time.time()
        for _ in range(5):
            deterministic_quick_sort(arr.copy())
        deterministic_time = (time.time() - start_time) / 5   

        print(f"Розмір масиву: {size}")
        print(f"   Рандомізований QuickSort: {randomized_time:.4f} секунд")
        print(f"   Детермінований QuickSort: {deterministic_time:.4f} секунд")



# Побудова графіку

def plot_results():
    array_sizes = [10000, 50000, 100000, 500000]
    randomized_times = []
    deterministic_times = []
    
    for size in array_sizes:
        arr = [random.randint(0, 100000) for _ in range(size)]
        
        start_time = time.time()
        for _ in range(5):
            randomized_quick_sort(arr.copy())
        randomized_time = (time.time() - start_time) / 5
        randomized_times.append(randomized_time)
        
        start_time = time.time()
        for _ in range(5):
            deterministic_quick_sort(arr.copy())
        deterministic_time = (time.time() - start_time) / 5
        deterministic_times.append(deterministic_time)

    plt.plot(array_sizes, randomized_times, label='Рандомізований QuickSort', marker='o')
    plt.plot(array_sizes, deterministic_times, label='Детермінований QuickSort', marker='o')
    plt.xlabel('Розмір масиву')
    plt.ylabel('Час виконання (секунди)')
    plt.legend()
    plt.title('Порівняння ефективності QuickSort')
    plt.grid(True)
    plt.show()

test_sorting_algorithms()
plot_results()