def binary_search_upper_bound(arr, target):
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2
        
        if arr[mid] < target:
            # Шукаємо в правій половині
            low = mid + 1
        else:
            # arr[mid] >= target
            # Це потенційна "верхня межа".
            # Запам'ятовуємо її, але пробуємо знайти меншу межу зліва.
            upper_bound = arr[mid]
            high = mid - 1

    return (iterations, upper_bound)

# Тестування
sorted_floats = [0.1, 1.5, 2.3, 3.8, 4.4, 5.9, 7.2, 8.1]
target_val = 4.0

result = binary_search_upper_bound(sorted_floats, target_val)
print(f"Масив: {sorted_floats}")
print(f"Шукаємо: {target_val}")
print(f"Результат (ітерації, upper_bound): {result}") 
# Очікується: upper_bound = 4.4 (бо це найменше число, яке >= 4.0)