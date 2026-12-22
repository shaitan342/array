"""Work with arrays."""
import numpy as np


def get_positive_int(promt):
    """Get positive value."""
    while True:
        try:
            value = int(input(promt))
            if value < 2:
                raise ValueError
            return value
        except ValueError:
            print('Размеры для массива долнжы быть заданы '
                  'положительными числами. Массив должен быт двумерным')


def check_for_mistakes(type_of_input, promt):
    """Check for mistaks."""
    while True:
        if type_of_input == 1:
            user_input = input(promt)
            try:
                new_list = list(map(int, user_input.split()))
                return new_list
            except ValueError:
                print('Введите целые числа через пробел.')

        if type_of_input == 2:
            user_input = input(promt)
            if user_input not in ('a', 'b', 'c', 'd', 'e', '0'):
                print('Введите один из представленных символов.')
            else:
                return user_input

        if type_of_input == 3:
            user_input = input(promt)
            if user_input in ('0', '1', '2', '3', '4'):
                return user_input
            else:
                print('Введите одно из представленных чисел.')


def input_array_size():
    """Input size of array."""
    width = get_positive_int('Введите ширину массива. ')
    height = get_positive_int('Введите высоту массива. ')
    return width, height


def create_array(width, height, is_random=False):
    """Create an array."""
    if not is_random:
        required_count = width * height
        numbers_input = (f'Введите целые числа через пробел в '
                         f'количестве {required_count}:\n')

        while True:
            numbers = check_for_mistakes(1, numbers_input)

            if len(numbers) == required_count:
                array = np.array(numbers).reshape(height, width)
                break
            else:
                print(f'Ошибка! Вы ввели {len(numbers)} чисел, '
                      f'а нужно ровно {required_count}. Попробуйте снова.\n')
    else:
        array = np.random.randint(0, 100 + 1, size=(height, width))
    return array


def choose_creating_array(width, height):
    """Choose which array to create."""
    print('1. Создать массив вручную',
          '2. Создать массив атоматически',
          '0. Выход', sep='\n')
    user_input = check_for_mistakes(3, 'Введите номер программы '
                                       'для ее выполнения: ')
    if user_input == '1':
        return create_array(width, height)
    if user_input == '2':
        return create_array(width, height, True)
    if user_input == '0':
        return None


def view_array(array):
    """View an array."""
    print(array)


def replace_elements(array):
    """Replace every element lower than 10 for 42."""
    array[array < 10] = 42
    view_array(array)


def replace_all_elements(array):
    """Replace every element for their squared version."""
    array = array ** 2
    view_array(array)


def calculate_summ(array):
    """Calculate sum of elements of every column and row."""
    sum_of_columns = array.sum(axis=0)
    sum_of_rows = array.sum(axis=1)
    print('Сумма каждого столбца: ', *sum_of_columns)
    print('Сумма каждой строки: ', *sum_of_rows)


def find_rows(array):
    """Find rows there is at least one element equals 10."""
    mask = np.any(array == 10, axis=1)
    row_index = np.where(mask)[0]
    print('Номера строк: ', *row_index)


def find_max_element(array):
    """Find row and column with max element."""
    max_value = array.max()
    positions = np.argwhere(array == max_value)
    row, column = positions[0]
    print(f'Номера строки и столбца с максимальным элементом '
          f'равны {row} и {column}')


def show_menu(array):
    """Show menu of functions for array."""
    while True:
        print('a. Заменить все элементы, которые меньше 10, числом 42',
              'b. Заменить все элеметы их квадратами',
              'c. Вычислить сумму элементов кадого столбца и строки',
              'd. Вывести номера строк, в которых есть хотя бы один элемент,'
              'равный 10',
              'e. Найти номер строки и столбца максимального элемента',
              '0. Выход', sep='\n')
        user_input = check_for_mistakes(2,
                                        'Введите букву функции '
                                        'для ее выполнения: ')
        if user_input == 'a':
            replace_elements(array)
        elif user_input == 'b':
            replace_all_elements(array)
        elif user_input == 'c':
            calculate_summ(array)
        elif user_input == 'd':
            find_rows(array)
        elif user_input == 'e':
            find_max_element(array)
        elif user_input == '0':
            break


def exit_programm():
    """Exit from programm."""
    print('Выход из программы. До свидания!')


def main():
    """Main."""
    column, row = None, None
    array = None
    while True:
        print('1. Ввод размера массива',
              '2. Создание массива',
              '3. Просмотр созданного массива',
              '4. Выполнение функций',
              '0. Выход', sep='\n')
        user_input = check_for_mistakes(3, 'Введите номер программы '
                                           'для ее выполнения: ')
        if user_input == '1':
            column, row = input_array_size()
        if user_input == '2':
            if column is None:
                print('Нельзя создать массив, сначала задайте его размер.')
                continue
            array = choose_creating_array(column, row)
            if array is None:
                continue
        if user_input == '3':
            if array is None:
                print('Нельзя посмотреть массив, сначала задайте его размер.')
                continue
            view_array(array)
        if user_input == '4':
            if array is None:
                print('Нельзя работать с массивом, сначала задайте его '
                      'размер.')
                continue
            show_menu(array)

        if user_input == '0':
            exit_programm()
            break


main()
