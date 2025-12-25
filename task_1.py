import queue
import time
import random

#Створюємо чергу
request_queue = queue.Queue()

#Лічильник для унікальних ID
request_id = 0

def generate_request():
    #Генерує нову заявку та додає її до черги
    global request_id
    request_id += 1
    request = {
        "id": request_id,
        "description": f"Заявка №{request_id}"
    }
    request_queue.put(request)
    print(f"➕ Додано: {request['description']}")

def process_request():
    #Обробляє заявку з черги
    if not request_queue.empty():
        request = request_queue.get()
        print(f"⚙️ Обробляється: {request['description']}")
        time.sleep(1)
        print(f"✅ Оброблено: {request['description']}")
    else:
        print("📭 Черга порожня, немає заявок для обробки")

def main():
    print("Система обробки заявок запущена")
    print("1 — Створити заявку")
    print("2 — Обробити заявку")
    print("0 — Вийти")

    while True:
        choice = input("\nОберіть дію: ")

        if choice == "1":
            generate_request()
        elif choice == "2":
            process_request()
        elif choice == "0":
            print("Завершення роботи програми")
            break
        else:
            print("Невірний вибір")

if __name__ == "__main__":
    main()