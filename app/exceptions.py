class CustomExceptionA(Exception):
    status_code = 400
    error = "condition_failed"

    def __init__(self, message: str = "Условие не выполнено"):
        self.message = message


class CustomExceptionB(Exception):
    status_code = 404
    error = "resource_not_found"

    def __init__(self, message: str = "Ресурс не найден"):
        self.message = message
