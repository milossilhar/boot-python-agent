# test_write_file.py

import unittest

from functions.write_file import write_file

class TestWriteFile(unittest.TestCase):
    def test_write_file_to_calculator_root(self):
        print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    def test_write_file_to_calculator_subdir_pkg(self):
        print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

    def test_write_file_to_outside_working_dir(self):
        print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    unittest.main()