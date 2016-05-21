import os
import shutil
import subprocess
import unittest
import datetime


from traildb.traildb import Filter


class TestFilter(unittest.TestCase):
    def test_filter_new(self):
        Filter("hi", "bye")
   

if __name__ == '__main__':
    unittest.main()
