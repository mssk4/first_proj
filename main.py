import random
# Проверка пароля на соответствие критериям надёжности
def check_password_strength(password):
    reasons = []
    if len(password) < 8:
        reasons.append("Пароль короче 8 символов.")
    has_lower = False
    has_upper = False
    has_digit = False
    has_spec = False
    for c in password:
        if c in "abcdefghijklmnopqrstuvwxyz":
            has_lower = True
        elif c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            has_upper = True
        elif c in "0123456789":
            has_digit = True
        elif c in "!@#$%^&*()-+":
            has_spec = True
    if not has_lower:
        reasons.append("Нет ни одной строчной буквы (a-z).")
    if not has_upper:
        reasons.append("Нет ни одной заглавной буквы (A-Z).")
    if not has_digit:
        reasons.append("Нет ни одной цифры (0-9).")
    if not has_spec:
        reasons.append("Нет ни одного специального символа (!@#$%^&*()-+).")
    return reasons  # Пустой список — значит пароль надёжный
# Получение от пользователя набора символов, которые можно использовать в пароле
def get_user_pool():
    print("Выберите символы для генерации пароля.")
    use_lowercase = input("Использовать строчные латинские буквы (a-z)? (y/n): ").lower() == "y"
    use_uppercase = input("Использовать заглавные латинские буквы (A-Z)? (y/n): ").lower() == "y"
    use_digits    = input("Использовать цифры (0-9)? (y/n): ").lower() == "y"
    use_special   = input("Использовать спецсимволы (!@#$%^&*()-+)? (y/n): ").lower() == "y"
    pool = ""
    if use_lowercase:
        pool += "abcdefghijklmnopqrstuvwxyz"
    if use_uppercase:
        pool += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if use_digits:
        pool += "0123456789"
    if use_special:
        pool += "!@#$%^&*()-+"
    if not pool:
        print("Нужно выбрать хотя бы один тип символов. Попробуйте ещё раз.")
        return get_user_pool()
    return pool
# Генерация случайного пароля заданной длины из выбранного пула символов
def generate_password(pool, length):
    return ''.join(random.choices(pool, k=length))
# --- ОСНОВНОЙ КОД ---
while True:
    length_input = input("Введите желаемую длину пароля (мин. 8): ")
    if not length_input.isdigit():
        print("Введите целое число!")
        continue
    length = int(length_input)
    if length < 8:
        print(f"Сгенерирован слабый пароль (длина {length}).")
        print("Пароль не прошёл проверку по следующим причинам:")
        print("- Пароль короче 8 символов.")
        choice = input("Попробовать снова? (y/n): ").lower()
        if choice != "y":
            print("Завершение работы.")
            exit()
        continue
    break
pool = get_user_pool()
while True:
    password = generate_password(pool, length)
    reasons = check_password_strength(password)
    if reasons:
        print(f"Сгенерирован слабый пароль: {password}")
        print("Пароль не прошёл проверку по следующим причинам:")
        for reason in reasons:
            print("-", reason)
        choice = input("Сгенерировать новый пароль? (y/n): ").lower()
        if choice != "y":
            print("Завершение работы.")
            break
    else:
        print(f"Ваш сгенерированный надёжный пароль: {password}")
        break
