import json

def dict_list_to_json(dict_list, filename):
    """
    Преобразует список словарей в JSON-строку и сохраняет в файл
    :param dict_list: Список словарей
    :param filename: Имя файла для сохранения JSON строки
    :return JSON-строка или None в случае ошибки
    """
    try:
        json_str = json.dumps(dict_list, ensure_ascii=False)
        # это функция модуля json в Python, которая преобразует объект Python в строку в формате JSON
        with open(filename, "w", encoding="utf-8") as file:
            file.write(json_str)
        return json_str
    except (TypeError, ValueError, IOError) as e:
        print(f"Ошибка при преобразовании списка словарей в JSON или записи в файл")
        return None

def json_to_list_dict(filename):
    try:
        with open(filename, 'r', encoding="utf-8") as file:
            json_str = file.read()
            dict_list = json.loads(json_str)
            return dict_list
    except(ValueError, TypeError, IOError) as e:
        print(f"Ошибка при чтении файла JSON или преобразования в список словарей. {e}")