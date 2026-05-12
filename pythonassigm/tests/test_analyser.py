#test_analyse_twice (tests.test_analyser.TestAnalyser.test_analyse_twice) ... ok
#test_result_has_required_keys (tests.test_analyser.TestAnalyser.test_result_has_required_keys) ... ok
#test_result_is_not_empty (tests.test_analyser.TestAnalyser.test_result_is_not_empty) ... ok
#test_total_students (tests.test_analyser.TestAnalyser.test_total_students) ... ok

#----------------------------------------------------------------------
#Ran 4 tests in 0.001s

#OK

import unittest
from analytics.analyser import CountryAnalyser

class TestAnalyser(unittest.TestCase):
    def setUp(self):
        # Создаем маленькую тестовую базу (5 строк), как просит инструкция
        self.sample = [
            {"country": "USA", "student_id": "S1", "age": "20", "gender": "M", "GPA": "3.5"},
            {"country": "India", "student_id": "S2", "age": "21", "gender": "F", "GPA": "3.0"},
            {"country": "USA", "student_id": "S3", "age": "22", "gender": "M", "GPA": "3.8"},
            {"country": "Canada", "student_id": "S4", "age": "20", "gender": "F", "GPA": "2.9"},
            {"country": "India", "student_id": "S5", "age": "23", "gender": "M", "GPA": "3.2"}
        ]

    def test_result_is_not_empty(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        # Проверяем, что в результате ровно 5 студентов
        self.assertEqual(analyser.result["total_students"], 5)

    def test_result_has_required_keys(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        # Ключи для Варианта B: total_countries, top_3, all_countries
        self.assertIn("total_countries", analyser.result)
        self.assertIn("top_3", analyser.result)
        self.assertIn("all_countries", analyser.result)

    def test_analyse_twice(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        result1 = analyser.result.copy()
        analyser.analyse()
        self.assertEqual(analyser.result, result1)

if __name__ == '__main__':
    unittest.main()