# Запитуємо пароль у користувача
password = input("Введіть пароль для перевірки: ")

# 1. Рахуємо довжину (функція len)
length = len(password)

# 2. Перевіряємо умови:
# password[0].isupper() — чи перша літера велика
if length > 8 and password[0].isupper():
    result = "Пароль надійний"
else:
    result = "Пароль слабкий"

# 3. Виводимо результат, як просять у завданні
print(f"Кількість символів: {length}")
print(result)
