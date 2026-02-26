import random
import time
from phrases import (
    GREETINGS, YES_INPUTS, NO_INPUTS,
    CORRECT_FAST, CORRECT_SLOW, WRONG,
    AGAIN, GOODBYE, RESULTS
)


def normalize(text):
    """Убирает пробелы и приводит к нижнему регистру."""
    return text.strip().lower().replace(" ", "")


def is_yes(text):
    """Проверяет, является ли ответ согласием."""
    return normalize(text) in YES_INPUTS


def is_no(text):
    """Проверяет, является ли ответ отказом."""
    return normalize(text) in NO_INPUTS


def generate_example():
    """Генерирует пример с двузначными числами."""
    a = random.randint(10, 99)
    b = random.randint(10, 99)
    op = random.choice(["+", "-", "*", "/"])
    
    # Для деления делаем число a кратным b для целого ответа
    if op == "/":
        b = random.randint(2, 9)
        a = b * random.randint(10, 99 // b)
    
    question = f"{a} {op} {b}"
    
    if op == "+":
        answer = a + b
    elif op == "-":
        answer = a - b
    elif op == "*":
        answer = a * b
    else:
        answer = a // b
    
    return question, answer


def main():
    print(random.choice(GREETINGS))
    name = input("Как тебя зовут? ").strip()
    print(f"Приятно познакомиться, {name}! Начинаем? ")
    
    response = input("> ")
    if is_no(response):
        print(random.choice(GOODBYE))
        return
    
    correct_count = 0
    total_count = 0
    total_time = 0.0
    
    while True:
        question, correct_answer = generate_example()
        print(f"\nСколько будет {question}?")
        
        start_time = time.time()
        user_answer = input("> ")
        elapsed = time.time() - start_time
        total_time += elapsed
        total_count += 1
        
        try:
            user_num = int(user_answer)
        except ValueError:
            print("Эй, это не число! Попробуй ещё раз.")
            continue
        
        if user_num == correct_answer:
            correct_count += 1
            if elapsed < 5:
                print(random.choice(CORRECT_FAST))
            else:
                print(random.choice(CORRECT_SLOW))
        else:
            print(random.choice(WRONG) + f" Правильный ответ: {correct_answer}")
        
        print(random.choice(AGAIN))
        response = input("> ")
        
        if is_no(response) or is_yes(response) == False and is_no(response) == False:
            # Если ответ не распознан — спрашиваем прямо
            if not is_yes(response):
                break
    
    print()
    print(random.choice(RESULTS).format(
        correct=correct_count,
        total=total_count,
        time=total_time
    ))
    print(random.choice(GOODBYE))


if __name__ == "__main__":
    main()


