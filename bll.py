import dal

class EmptyTitleError(Exception):    # своя ошибка: «пустое название»
    pass

def list_tasks():
    return dal.get_all()

def count_tasks():
    return len(dal.get_all())

def create_task(title):
    title = title.strip()            # убрать пробелы по краям
    # if title == "":
    #     raise EmptyTitleError()      # правило нарушено → ошибка
    dal.add(title)
    return title