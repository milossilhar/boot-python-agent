# test_get_files_info.py

import unittest

from functions.get_files_info import get_files_info

class TestGetFilesInfo(unittest.TestCase):
    def test_list_files_in_calculator_root(self):
        print(get_files_info('calculator', '.'))
    
    def test_list_files_in_calculator_subdir_pkg(self):
        print(get_files_info('calculator', 'pkg'))
    
    def test_get_info_for_calculator_main_py(self):
        print(get_files_info('calculator', 'main.py'))
    
    def test_path_does_not_exist_under_calculator(self):
        print(get_files_info('calculator', '/bin'))
      
    def test_reject_path_outside_working_dir(self):
        print(get_files_info('calculator', '../'))

if __name__ == "__main__":
    unittest.main()