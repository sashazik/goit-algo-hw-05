import timeit
import os

# 1. Алгоритм Кнута-Морріса-Пратта (KMP)
def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    M = len(pattern)
    N = len(text)
    if M == 0: return 0
    lps = compute_lps(pattern)
    i = j = 0
    while i < N:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == M:
            return i - j
        elif i < N and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

# 2. Алгоритм Боєра-Мура (Варіант Хорспула)
def build_shift_table(pattern):
    table = {}
    length = len(pattern)
    for i in range(length - 1):
        table[pattern[i]] = length - 1 - i
    return table

def boyer_moore_search(text, pattern):
    shift_table = build_shift_table(pattern)
    M = len(pattern)
    N = len(text)
    if M == 0: return 0
    i = 0
    while i <= N - M:
        j = M - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        # Зсув по символу в тексті, що відповідає кінцю шаблону
        shift = shift_table.get(text[i + M - 1], M)
        i += shift
    return -1

# 3. Алгоритм Рабіна-Карпа
def rabin_karp_search(text, pattern):
    d = 256
    q = 101
    M = len(pattern)
    N = len(text)
    if M == 0: return 0
    if M > N: return -1
    
    p = 0
    t = 0
    h = 1
    for i in range(M - 1):
        h = (h * d) % q

    for i in range(M):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(N - M + 1):
        if p == t:
            if text[i:i+M] == pattern:
                return i
        if i < N - M:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + M])) % q
            if t < 0:
                t = t + q
    return -1

# --- Блок тестування ---

def benchmark(algo, text, pattern, label):
    # Використовуємо globals для передачі змінних у scope timeit
    stmt = lambda: algo(text, pattern)
    times = timeit.repeat(stmt, number=10, repeat=3)
    print(f"   {label:15}: {min(times):.6f} сек")

def run_tests(article_text, title):
    print(f"\n--- {title} (Довжина: {len(article_text)}) ---")
    
    real_sub = "даних"
    fake_sub = "павукоферма"

    print(f"Пошук існуючого підрядка ('{real_sub}'):")
    benchmark(boyer_moore_search, article_text, real_sub, "Boyer-Moore")
    benchmark(kmp_search, article_text, real_sub, "KMP")
    benchmark(rabin_karp_search, article_text, real_sub, "Rabin-Karp")

    print(f"Пошук вигаданого підрядка ('{fake_sub}'):")
    benchmark(boyer_moore_search, article_text, fake_sub, "Boyer-Moore")
    benchmark(kmp_search, article_text, fake_sub, "KMP")
    benchmark(rabin_karp_search, article_text, fake_sub, "Rabin-Karp")

# Завантаження файлів
file1_path = r"C:\Users\sasha\python_foulder\python-hw-02-01\hw-05\стаття1.txt"
file2_path = r"C:\Users\sasha\python_foulder\python-hw-02-01\hw-05\стаття2.txt"

try:
    with open(file1_path, "r", encoding="windows-1251", errors="ignore") as f:
        article1 = f.read()

    with open(file2_path, "r", encoding="windows-1251", errors="ignore") as f:
        article2 = f.read()
    
    run_tests(article1, "Стаття 1")
    run_tests(article2, "Стаття 2")

except FileNotFoundError as e:
    print(f"Помилка: Файл не знайдено. {e}")
    print("Переконайтеся, що файли 'стаття1.txt' та 'стаття2.txt' знаходяться в одній папці зі скриптом.")