from collections import deque

def is_palindrome(text: str) -> bool:
    #Нормалізація рядка: знижуємо регістр і прибираємо пробіли
    normalized_text = text.replace(" ", "").lower()

    #Створюємо двосторонню
    char_deque = deque()

    #Додаємо всі символи
    for char in normalized_text:
        char_deque.append(char)

    #Порівнюємо символи з обох кінців
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False

    return True

print(is_palindrome("abba"))                
print(is_palindrome("AbBa"))                 
print(is_palindrome("А роза упала на лапу Азора")) 
print(is_palindrome("Python"))               
print(is_palindrome("race car"))    