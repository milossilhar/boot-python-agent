# test_get_file_content.py

import unittest

from functions.get_file_content import get_file_content

class TestGetFileContent(unittest.TestCase):
    def test_long_file(self):
        print(get_file_content('calculator', 'lorem.txt'))

    def test_read_calculator_main_py(self):
        print(get_file_content("calculator", "main.py"))

    def test_read_calculator_pkg_calculator_py(self):
        print(get_file_content("calculator", "pkg/calculator.py"))

    def test_read_outside_working_dir_returns_error(self):
        print(get_file_content("calculator", "/bin/cat"))

    def test_read_nonexistent_file_returns_error(self):
        print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    unittest.main()