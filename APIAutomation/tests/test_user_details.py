"""
Tests related to users
"""
import pytest

from APIAutomation.Routes.api_endpoints import Endpoints
from APIAutomation.TestData.test_data import TestData


class TestUser:

    endpoints = Endpoints()
    testdata = TestData()

    def test_get_users(self, api_client):
        """
        https://reqres.in/api/users
        """
        session = api_client
        resp = session.get("/api/users", session.headers)
        assert resp.status_code == 200, "We are not getting user details"
        print(resp.json())

    @pytest.mark.user
    def test_create_user_account(self, api_client):
        """
        Test verify user account creation
        """
        try:
            session = api_client
            resp = session.post(self.endpoints.create_account_endpoint, data=self.testdata.create_user_account_data)
            assert resp.status_code == 200, "api call is not successful"
            resp = resp.json()
            assert resp['message'] == 'User created!', "user is already exists"
        except Exception as e:
            raise Exception("got the exception:", e)

    @pytest.mark.update_user
    def test_replace_user_data(self, api_client):
        session = api_client
        resp = session.put(self.endpoints.update_account_endpoint, data=self.testdata.replace_user_account_data)
        assert resp.status_code == 200, "put api all is failed"
        resp = resp.json()
        print(resp)
        assert resp['message'] == 'User updated!', 'user is  not updated'

        # user_resp = session.get(self.endpoints)

