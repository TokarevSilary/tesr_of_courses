import unittest
from first_function import fio

work_time = True


class TestFio(unittest.TestCase):
    def test_work(self):
        params = (
            (["Иванов", "Иван", "Иванов"], "ИИИ"),
            (["Семенова", "Иванова", "Григорьевна"], "СИГ"),
            (["Лиронов", "Хазманов", "Артемович"], "ЛХА"),
        )
        for i, (information, expected) in enumerate(params):
            with self.subTest(i):
                result = fio(information)
                self.assertEqual(expected, result)

    @unittest.expectedFailure
    def test_not_importent(self):
        result = fio(["Иванов", "Иван", "Иванов"])
        self.assertEqual(result, "МВТ")

    @unittest.skipIf(work_time, "какая-то причина")
    def test_examol(self):
        pass
