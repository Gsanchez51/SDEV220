import unittest

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)


if __name__ == "__main__":
    unittest.main()

"""
Test Results:

Unit ran successfully and returned OK. Python
executed one test and confirmed that the sum function 
correctly added the nnumbers 1, 2, 3, and returned 6.

Test passed with no error or failures as the 
results mached the expected results.

Sum function works correctly for this test using the integers.
"""