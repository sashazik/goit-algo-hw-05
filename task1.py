class HashTable:
    def __init__(self, size):
        self.size = size
        # Ініціалізуємо таблицю пустими списками, а не None
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        # Перевіряємо, чи є вже такий ключ у бакеті, щоб оновити значення
        for pair in self.table[key_hash]:
            if pair[0] == key:
                pair[1] = value
                return True
        
        # Якщо ключа немає, додаємо нову пару
        self.table[key_hash].append(key_value)
        return True

    def get(self, key):
        key_hash = self.hash_function(key)
        for pair in self.table[key_hash]:
            if pair[0] == key:
                return pair[1]
        return None

    # --- Новий метод ---
    def delete(self, key):
        key_hash = self.hash_function(key)
        # Проходимо по бакету
        for i, pair in enumerate(self.table[key_hash]):
            if pair[0] == key:
                # Видаляємо пару за індексом у списку бакета
                self.table[key_hash].pop(i)
                return True  # Успішно видалено
        return False  # Ключ не знайдено

# Тестування
H = HashTable(5)
H.insert("apple", 10)
H.insert("orange", 20)
H.insert("banana", 30)

print(f"Apple: {H.get('apple')}") 
H.delete("apple")
print(f"Apple after delete: {H.get('apple')}") # Має бути None
print(f"Orange: {H.get('orange')}") # Має залишитися 20