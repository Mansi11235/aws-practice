

def validate_input(func):
    def wrapper(*args, **kwargs):
        # todo_id: str = args[0]
        # if not todo_id.isnumeric():
        #     return {"message": "path parameter is not numeric"}
        print('args: ', args)
        print('kwargs: ', kwargs)
        func(*args, **kwargs)
    return wrapper
