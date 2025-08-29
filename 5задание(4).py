import random
import datetime
from array import array

# ---------------- Задание 4 ----------------
def random_dates(count: int = 10) -> None:
    today = datetime.date.today()
    start_date = today - datetime.timedelta(days=5*365)

    dates = []
    for _ in range(count):
        random_days = random.randint(0, (today - start_date).days)
        date = start_date + datetime.timedelta(days=random_days)
        dates.append(date)

    # массив из timestamp (для array требуется числовой тип)
    date_array = array('q', [int(d.strftime("%s")) for d in dates])

    # сортировка для наглядности
    date_list = [datetime.date.fromtimestamp(ts) for ts in date_array]
    date_list.sort()

    for i in range(len(date_list) - 1):
        d1, d2 = date_list[i], date_list[i+1]
        diff = abs((d2 - d1).days)
        print(f"Разница между {d1} и {d2}: {diff} дней")


if __name__ == "__main__":
    random_dates()
