import unittest

from UI_create import username_yandex


class SeleniumTest(unittest.TestCase):
    def test_uncorrect_login(self):
        result = username_yandex("emailid@lambdatest.com")
        assert result in [
            "Please use Latin letters, numbers, dots, and dashes",
            "Invalid username",
        ]

    def test_lohin_not_exist(self):
        result = username_yandex("john.doe-01@yandex.ru")
        assert result in [
            "Unfortunately, this username is already taken",
            "Username is either incorrect or has been deleted",
        ]
