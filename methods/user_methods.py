import requests
import random
import allure
import string


from data import BASE_URL, USER_REGISTER_URL, USER_LOGIN_URL, USER_UPDATE_URL


class UserMethods:
    @allure.step("Создание пользователя с заполнением всех полей")
    def create_user_successful(self, params=None):
        if params is None:
            params = self.generate_user_data_with_all_fields()

        response = requests.post(f'{BASE_URL}{USER_REGISTER_URL}', data = params)
        return response.json(), response.status_code


    @allure.step("Авторизация пользователя")
    def login_user_successful(self, params):
        response = requests.post(f'{BASE_URL}{USER_LOGIN_URL}', data = params)
        return response.json(), response.status_code

    @allure.step("Изменение данных пользователя")
    def update_user_successful(self, headers, params):
        response = requests.patch(f'{BASE_URL}{USER_UPDATE_URL}', headers=headers, json = params)
        return response.json(), response.status_code, response.json().get('user')







    @staticmethod
    # метод для генерации данных для тестовых пользователей со всеми заполненными полями
    def generate_user_data_with_all_fields():
        # генерируем строку, состоящую только из латинских букв нижнего регистра, чтобы потом
        # переиспользовать его для каждого из значений полей
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

            # генерируем логин, пароль и имя пользователя

        login = generate_random_string(10)
        password = generate_random_string(10)
        name = generate_random_string(10)
        return {
            "login": login,
            "password": password,
            "name": name
        }