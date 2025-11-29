"""
Порівняння алгоритмів сортування: злиттям, вставками та Timsort
"""

import timeit
import random
from typing import List, Callable


def merge_sort(arr: List[int]) -> List[int]:
    """
    Алгоритм сортування злиттям (Merge Sort)
    Часова складність: O(n log n) у всіх випадках
    Просторова складність: O(n)
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    """Злиття двох відсортованих масивів"""
    merged = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged


def insertion_sort(arr: List[int]) -> List[int]:
    """
    Алгоритм сортування вставками (Insertion Sort)
    Часова складність: O(n²) у гіршому випадку, O(n) у кращому
    Просторова складність: O(1)
    """
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    
    return arr


def timsort(arr: List[int]) -> List[int]:
    """
    Timsort (вбудований sorted() Python)
    Часова складність: O(n log n) у гіршому випадку, O(n) у кращому
    """
    return sorted(arr)


def generate_random_array(size: int) -> List[int]:
    """Генерація випадкового масиву"""
    return [random.randint(0, 10000) for _ in range(size)]


def generate_sorted_array(size: int) -> List[int]:
    """Генерація відсортованого масиву"""
    return list(range(size))


def generate_reverse_sorted_array(size: int) -> List[int]:
    """Генерація масиву, відсортованого у зворотному порядку"""
    return list(range(size, 0, -1))


def generate_partially_sorted_array(size: int) -> List[int]:
    """Генерація частково відсортованого масиву (70% відсортовано)"""
    arr = list(range(size))
    # Перемішуємо тільки 30% елементів
    num_to_shuffle = size // 3
    indices = random.sample(range(size), num_to_shuffle)
    for i in range(len(indices) - 1):
        idx1, idx2 = indices[i], indices[i + 1]
        arr[idx1], arr[idx2] = arr[idx2], arr[idx1]
    return arr


def measure_time(sort_func: Callable, arr: List[int], number: int = 1) -> float:
    """
    Вимірює час виконання функції сортування
    
    Args:
        sort_func: Функція сортування
        arr: Масив для сортування
        number: Кількість повторень для точнішого вимірювання
    
    Returns:
        Середній час виконання в секундах
    """
    timer = timeit.Timer(lambda: sort_func(arr.copy()))
    time_taken = timer.timeit(number=number)
    return time_taken / number


def run_comparison():
    """Основна функція для порівняння алгоритмів"""
    
    # Розміри масивів для тестування
    sizes = [100, 500, 1000, 2000, 5000]
    
    # Типи даних для тестування
    data_types = {
        'Випадковий': generate_random_array,
        'Відсортований': generate_sorted_array,
        'Зворотний': generate_reverse_sorted_array,
        'Частково відсортований': generate_partially_sorted_array
    }
    
    # Алгоритми для порівняння
    algorithms = {
        'Merge Sort': merge_sort,
        'Insertion Sort': insertion_sort,
        'Timsort (sorted)': timsort
    }
    
    print("=" * 100)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ: MERGE SORT vs INSERTION SORT vs TIMSORT")
    print("=" * 100)
    print()
    
    for data_type_name, data_generator in data_types.items():
        print(f"\n{'=' * 100}")
        print(f"ТИП ДАНИХ: {data_type_name.upper()}")
        print(f"{'=' * 100}")
        print()
        print(f"{'Розмір':<10} {'Merge Sort':<20} {'Insertion Sort':<20} {'Timsort':<20}")
        print("-" * 100)
        
        for size in sizes:
            # Генеруємо тестові дані
            test_data = data_generator(size)
            
            # Встановлюємо кількість повторень залежно від розміру
            number_of_runs = max(1, 10 // (size // 100))
            
            results = []
            for algo_name, algo_func in algorithms.items():
                try:
                    time_taken = measure_time(algo_func, test_data, number=number_of_runs)
                    results.append(f"{time_taken:.6f}s")
                except Exception as e:
                    results.append(f"Error: {str(e)[:10]}")
            
            print(f"{size:<10} {results[0]:<20} {results[1]:<20} {results[2]:<20}")
        
        print()


def run_detailed_analysis():
    """Детальний аналіз на великих масивах"""
    
    print("\n" + "=" * 100)
    print("ДЕТАЛЬНИЙ АНАЛІЗ НА ВЕЛИКИХ МАСИВАХ")
    print("=" * 100)
    print()
    
    large_sizes = [10000, 50000]
    
    print(f"{'Розмір':<15} {'Тип даних':<25} {'Merge Sort':<20} {'Timsort':<20}")
    print("-" * 100)
    
    for size in large_sizes:
        # Випадковий масив
        random_data = generate_random_array(size)
        merge_time = measure_time(merge_sort, random_data, number=1)
        timsort_time = measure_time(timsort, random_data, number=1)
        print(f"{size:<15} {'Випадковий':<25} {merge_time:.6f}s{'':<10} {timsort_time:.6f}s")
        
        # Відсортований масив
        sorted_data = generate_sorted_array(size)
        merge_time = measure_time(merge_sort, sorted_data, number=1)
        timsort_time = measure_time(timsort, sorted_data, number=1)
        print(f"{size:<15} {'Відсортований':<25} {merge_time:.6f}s{'':<10} {timsort_time:.6f}s")
        
        # Частково відсортований
        partial_data = generate_partially_sorted_array(size)
        merge_time = measure_time(merge_sort, partial_data, number=1)
        timsort_time = measure_time(timsort, partial_data, number=1)
        print(f"{size:<15} {'Частково відсортований':<25} {merge_time:.6f}s{'':<10} {timsort_time:.6f}s")
        
        print()


def print_conclusions():
    print()
    print("Детальні висновки збережено у файлі README.md")
    print("Дивіться README.md для повного аналізу результатів.")


def main():
    """Головна функція програми"""
    
    print("\n🔍 ПОЧАТОК АНАЛІЗУ АЛГОРИТМІВ СОРТУВАННЯ\n")
    
    # Встановлюємо seed для відтворюваності результатів
    random.seed(42)
    
    # Запускаємо порівняння
    run_comparison()
    
    # Детальний аналіз на великих масивах
    run_detailed_analysis()
    
    # Виводимо висновки
    print_conclusions()
    
    print("\n✅ АНАЛІЗ ЗАВЕРШЕНО\n")


if __name__ == "__main__":
    main()
