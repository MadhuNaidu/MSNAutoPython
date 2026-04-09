"""
We can have a methods for api client. GET, POST, PATCH, PUT and DELETE
"""

import requests


class APIClient:

    # headers = {'x-api-key': 'pro_864ac80136efc57b38f26aef5d0dafd132f23ce152a74e2b8e0bd22da0ee9077'}
    #
    # def __init__(self, base_url):
    #     self.base_url = base_url
    #     self.headers = self.headers
    #
    # def get(self, endpoint, headers=None):
    #     resp = requests.get(f"{self.base_url}{endpoint}", headers=headers)
    #     return resp
    #
    # def post(self, endpoint, headers=None, data=None):
    #     resp = requests.post(f"{self.base_url}{endpoint}", headers=headers, data=data)
    #     return resp
    #
    # def patch(self):
    #     pass
    #
    # def put(self):
    #     pass

    # def delete(self):
    #     pass

    # headers = {'x-api-key': 'pro_864ac80136efc57b38f26aef5d0dafd132f23ce152a74e2b8e0bd22da0ee9077'}

    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint, headers=None):
        resp = requests.get(f"{self.base_url}{endpoint}", headers=headers)
        return resp

    def post(self, endpoint, headers=None, data=None):
        resp = requests.post(f"{self.base_url}{endpoint}", headers=headers, data=data)
        return resp

    def patch(self):
        pass

    def put(self, endpoint, headers=None, data=None):
        resp = requests.put(f"{self.base_url}{endpoint}", headers=headers, data=data)
        return resp