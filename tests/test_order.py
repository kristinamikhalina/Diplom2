import allure
import pytest

from methods.order_methods import OrderMethods

class TestOrder:

    @allure.title("Создание заказа с авторизацией и с корректным хешем")
    def test_create_order_with_authorization(self, create_and_delete_user):
        user = create_and_delete_user
        headers = {
            'Authorization': user['access_token']
        }
        order = OrderMethods()
        first, second = order.get_ids_of_ingredient()
        params = {
            "ingredients": [first, second]
        }
        response_json, status_code, owner, order_id = order.create_order_successful(headers, params)
        assert status_code == 200 and owner['email'] == user['email'] and owner['name'] == user['name']

    @allure.title("Создание заказа без авторизации и с корректным хешем")
    def test_create_order_without_authorization(self, create_and_delete_user):
        user = create_and_delete_user
        headers = None
        order = OrderMethods()
        first, second = order.get_ids_of_ingredient()
        params = {
            "ingredients": [first, second]
        }
        response_json, status_code, owner, id = order.create_order_successful(headers, params)
        assert status_code == 200 and 'email' not in response_json.get('order', {}) and 'name' not in response_json.get(
            'order', {})

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, create_and_delete_user):
        user = create_and_delete_user
        headers = None
        order = OrderMethods()
        params = {
            "ingredients": []
        }
        response_json, status_code, owner, id = order.create_order_successful(headers, params)
        message = "Ingredient ids must be provided"
        assert status_code == 400 and response_json["message"] == message

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_incorrect_ingredients(self, create_and_delete_user):
        user = create_and_delete_user
        headers = {
            'Authorization': user['access_token']
        }
        order = OrderMethods()
        params = {
            "ingredients": ["hshhs7386d", "djdhgc028263"]
        }
        status_code = order.create_order_with_incorrect_ids(headers, params)
        assert status_code == 500


    @allure.title("Получение заказов пользователя от неавторизованного пользователя")
    def test_get_user_orders_with_authorization(self, create_and_delete_user):
        user = create_and_delete_user
        headers = {
            'Authorization': user['access_token']
        }
        order = OrderMethods()
        first, second = order.get_ids_of_ingredient()
        params = {
            "ingredients": [first, second]
        }
        response_json, status_code, owner, _id = order.create_order_successful(headers, params)
        id_posted_order = _id
        response_json, status_code, _id = order.get_order_of_user(headers)
        id_order_of_user = _id
        assert id_posted_order == id_order_of_user

    @allure.title("Получение заказов пользователя от авторизованного пользователя")
    def test_get_user_orders_without_authorization(self):
        order = OrderMethods()
        headers = None
        response_json, status_code, id = order.get_order_of_user(headers)
        message = "You should be authorised"
        assert status_code == 401 and response_json["message"] == message
