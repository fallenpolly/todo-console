import json
try:
    with open('tasks.json', encoding='utf-8') as task_file:
        tasks = json.load(task_file)
except FileNotFoundError:
    tasks = []


def read_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return None


def one():
    title = input('Введите название задачи: ').strip()
    if not title:
        return '\n!!! Название задачи не может быть пустым.\n'

    new_id = max((task['id'] for task in tasks), default=0) + 1
    tasks.append({
        'id': new_id,
        'title': title,
        'completed': False
    })
    with open('tasks.json', 'w', encoding='utf-8') as task_file:
        json.dump(tasks, task_file, ensure_ascii=False, indent=4)
    return f'\n* Задача "{title}" добавлена в список дел.\n'



def two():
    if not tasks:
        return '\n!!! Список задач пуст.'

    return "\n".join(
        f'{task["id"]}. {task["title"]} - {"выполнена" if task["completed"] else "не выполнена"}'
        for task in tasks
    )

    
def three():
    completed_id = read_int('\nВведите ID задачи, которую хотите отметить выполненной: ')
    if completed_id is None:
        return '\n!!! Некорректный ввод. Введите числовой ID.'

    for task in tasks:
        if completed_id == task['id']:
            if task['completed']:
                return f'\n!!! Задача "{task["title"]}" уже отмечена как выполненная.'

            task['completed'] = True
            with open('tasks.json', 'w', encoding='utf-8') as task_file:
                json.dump(tasks, task_file, ensure_ascii=False, indent=4)
            return f'\n* Задача "{task["title"]}" отмечена как выполненная.'

    return f'\n!!! Задача с ID {completed_id} не найдена.'
    

def four():
    delete_id = read_int('\nВведите ID задачи, которую хотите удалить: ')
    if delete_id is None:
        return '\n!!! Некорректный ввод. Введите числовой ID.'
    for task in tasks:
        if delete_id == task['id']:
            tasks.remove(task)
            with open('tasks.json', 'w', encoding='utf-8') as task_file:
                json.dump(tasks, task_file, ensure_ascii=False, indent=4)
            return f'\n* Задача "{task["title"]}" удалена из списка дел.'

    return f'\n!!! Задача с ID {delete_id} не найдена.'


def menu():
    while True:
        print()
        print('=== Список дел ===')
        print('1. Добавить задачу')
        print('2. Показать задачи')
        print('3. Отметить выполненной')
        print('4. Удалить задачу')
        print('5. Выход')
        print('==================')
        number = read_int('Выберите пункт меню: ')
        if number is None:
            print('\n!!! Некорректный ввод. Введите число от 1 до 5.')
            continue
        
        if number < 1 or number > 5:
            print('\n!!! Некорректный ввод. Введите число от 1 до 5.')

        if number == 1:
            print(one())
            input('Нажмите Enter, чтобы вернуться в меню...')

        if number == 2:
            print(two())
            print()
            input('Нажмите Enter, чтобы вернуться в меню...')
        
        if number == 3:
            print(three())
            print()
            input('Нажмите Enter, чтобы вернуться в меню...')

        if number == 4:
            print(four())
            print()
            input('Нажмите Enter, чтобы вернуться в меню...')

        if number == 5:
            print()
            input('Нажмите Enter, чтобы выйти...')
            break

if __name__ == "__main__":
    menu()