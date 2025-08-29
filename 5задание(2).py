import random
import statistics
import math

# ---------------- Задание 2 ----------------
def math_operations() -> None:
    numbers = [random.randint(1, 100) for _ in range(100)]

    mean = statistics.mean(numbers)
    median = statistics.median(numbers)
    stdev = statistics.stdev(numbers)
    sqrt_sum = math.sqrt(sum(numbers))

    print(f"Среднее: {mean:.2f}, Медиана: {median:.2f}, Стандартное отклонение: {stdev:.2f}, Корень из суммы: {sqrt_sum:.2f}")


if __name__ == "__main__":
    math_operations()
