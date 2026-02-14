from collections import Counter
import sys

def parse_log_line(line: str) -> dict:
    '''
    Розбирає рядок логу на словник з ключами:
    'date', 'time', 'level', 'information'
    '''
    keys_lst = ['date', 'time', 'level', 'information']
    return dict(zip(keys_lst, line.split(' ', 3)))

def load_logs(file_path: str) -> list:
    '''
    Завантажує всі рядки логу з файлу і перетворює їх у список словників.
    Обробляє помилки, якщо файл не знайдено або не вдається прочитати.
    '''
    try:
        with open(file_path, 'r', encoding='utf-8') as fh:
            return [parse_log_line(line.strip()) for line in fh if line.strip()]
    except FileNotFoundError:
        print(f"Помилка: файл '{file_path}' не знайдено.")
        sys.exit(1)
    except Exception as exce:
        print(f'Помилка при читанні файлу: {exce}')
        sys.exit(1)

def filter_logs_by_level(logs: list, level: str) -> list:
    '''
    Повертає список логів, які відповідають заданому рівню логування.
    '''
    level = level.upper()
    return [log for log in logs if log['level'] == level]

def count_logs_by_level(logs: list) -> dict:
    '''
    Підраховує кількість записів для кожного рівня логування.
    Використовує Counter для підрахунку елементів.
    '''
    return dict(Counter(log['level'].upper() for log in logs))  

def display_log_counts(counts: dict):
    '''
    Виводить таблицю з кількістю логів за кожним рівнем.
    Використовує фіксований порядок рівнів для читабельності.   
    '''
    print('Рівень логування | Кількість')
    print('-----------------|----------')
    for level in ['INFO', 'DEBUG', 'ERROR', 'WARNING']:
        print(f'{level:<17}|{counts.get(level, 0):<10}')
        # counts.get(level, 0) захищає від відсутніх ключів

def display_logs_by_level(logs: list, level: str):
    '''
    Виводить деталі логів для заданого рівня логування.
    '''
    if not logs:
        print(f"\nДеталі логів для рівня '{level.upper()}': немає записів.")
        return
    print(f"\nДеталі логів для рівня '{level.upper()}':")
    for log in logs:
        print(f"{log['date']} {log['time']} - {log['information']}")
        # Формат виводу: дата час - повідомлення

def main():
    '''
    Основна функція скрипта.
    '''
    if len(sys.argv) < 2:
        print("Використання: python log_analysis.py <шлях_до_файлу> [рівень_логування]")
        sys.exit(1)

    file_path = sys.argv[1]
    logs = load_logs(file_path) # Завантажуємо всі логи з файлу
    
    counts = count_logs_by_level(logs) # Підраховуємо кількість записів за рівнем

    display_log_counts(counts) # Виводимо таблицю

    # Якщо користувач вказав другий аргумент — фільтруємо і виводимо детальні логи
    if len(sys.argv) >= 3:
        level_arg = sys.argv[2].upper()
        filtered_logs = filter_logs_by_level(logs, level_arg)
        display_logs_by_level(filtered_logs, level_arg)

# Точка входу скрипта
if __name__ == '__main__':
    main()
