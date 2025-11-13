import json


def read():
    with open("DB/names.txt") as file:
        return file.read()

def write(new_data):
    with open("DB/names.txt", "a") as file:
        file.write(f'{new_data}\n')





    def get_db():
        with open("DB/json_DB.json", "r") as file:
            return json.load(file)

    @staticmethod
    def push_db(new_data: str):
        with open("DB/json_DB.json", "w") as file:
            json.dump(new_data, file)