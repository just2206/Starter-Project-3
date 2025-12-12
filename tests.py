import unittest
import sys
import os

# Add the current directory to the path to find boggle_solver.py
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

from boggle_solver import Boggle

class TestSuite_Grid_Size_Scalability(unittest.TestCase):
    """Test cases for different grid sizes - Category: Grid Size"""
    
    def test_2x2_grid(self):
        """Test Frame: Small grid with valid words"""
        grid = [["A", "B"], ["C", "D"]]
        dictionary = ["ab", "cd", "ac", "bd", "abc", "abd", "acd", "bcd"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["ABC", "ABD", "ACD", "BCD"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_4x4_grid(self):
        """Test Frame: Standard Boggle grid size"""
        grid = [["T", "W", "Y", "R"], ["E", "N", "P", "H"], ["G", "Z", "Qu", "R"], ["O", "N", "T", "A"]]
        dictionary = ["art", "ego", "gent", "get", "net", "new", "newt", "prat", "pry", "qua", "quart", "quartz", "rat", "tar", "tarp", "ten", "went", "wet", "arty", "not", "quar"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["ART", "ARTY", "EGO", "GENT", "GET", "NET", "NEW", "NOT", "PRAT", "PRY", "QUA", "QUAR", "QUART", "QUARTZ", "RAT", "TAR", "TARP", "TEN", "WENT", "WET"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_5x5_grid(self):
        """Test Frame: Larger grid with complex paths"""
        grid = [["A", "B", "C", "D", "E"], ["F", "G", "H", "I", "J"], ["K", "L", "M", "N", "O"], ["P", "Q", "R", "S", "T"], ["U", "V", "W", "X", "Y"]]
        dictionary = ["abc", "def", "ghi", "jkl", "mno", "pqr", "stu", "vwx", "abcdefghijklmnopqrstuvwxy"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["ABC", "GHI", "MNO", "PQR", "VWX"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

class TestSuite_Edge_Cases(unittest.TestCase):
    """Test cases for edge conditions - Category: Edge Cases"""
    
    def test_1x1_grid_no_valid_word(self):
        """Test Frame: Single cell grid with no valid words (minimum length 3)"""
        grid = [["A"]]
        dictionary = ["a", "b", "c"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_1x1_grid_valid_word(self):
        """Test Frame: Single cell grid with valid 3+ letter word"""
        grid = [["A"]]
        dictionary = ["aaa", "a", "aa"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_empty_grid(self):
        """Test Frame: Empty grid should handle gracefully"""
        grid = [[]]
        dictionary = ["hello", "there", "general", "kenobi"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_empty_dictionary(self):
        """Test Frame: Empty dictionary should return no solutions"""
        grid = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
        dictionary = []
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_single_word_dictionary(self):
        """Test Frame: Dictionary with single word"""
        grid = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
        dictionary = ["abc"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["ABC"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

class TestSuite_Qu_Special_Cases(unittest.TestCase):
    """Test cases for Qu special handling - Category: Special Characters"""
    
    def test_qu_tile_handling(self):
        """Test Frame: Qu tile should be treated as 'qu' in words"""
        grid = [["Qu", "A", "R"], ["T", "E", "R"], ["S", "T", "U"]]
        dictionary = ["qua", "quart", "quar", "quarts", "art", "rest"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["QUA", "QUART", "QUAR", "QUARTS", "ART", "REST"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_multiple_qu_tiles(self):
        """Test Frame: Multiple Qu tiles in grid"""
        grid = [["Qu", "Qu"], ["Qu", "Qu"]]
        dictionary = ["ququ", "qu", "quququ"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["QUQU", "QUQUQU"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

class TestSuite_Word_Patterns(unittest.TestCase):
    """Test cases for complex word patterns - Category: Word Patterns"""
    
    def test_circular_paths(self):
        """Test Frame: Words that form circular paths"""
        grid = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
        dictionary = ["abc", "cba", "def", "fed", "ghi", "ihg"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["ABC", "CBA", "DEF", "FED", "GHI", "IHG"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_overlapping_words(self):
        """Test Frame: Multiple words sharing common paths"""
        grid = [["C", "A", "T"], ["A", "R", "E"], ["T", "E", "D"]]
        dictionary = ["cat", "car", "care", "are", "red", "ted", "cared"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["CAT", "CAR", "CARE", "ARE", "RED", "TED", "CARED"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_long_words(self):
        """Test Frame: Long words spanning most of the grid"""
        grid = [["A", "B", "C", "D"], ["E", "F", "G", "H"], ["I", "J", "K", "L"], ["M", "N", "O", "P"]]
        dictionary = ["abcdefghijklmnop", "abcd", "efgh", "ijkl", "mnop"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["ABCD", "EFGH", "IJKL", "MNOP"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

class TestSuite_Grid_Content_Variations(unittest.TestCase):
    """Test cases for different grid content - Category: Grid Content"""
    
    def test_all_same_letters(self):
        """Test Frame: Grid with all same letters"""
        grid = [["A", "A", "A"], ["A", "A", "A"], ["A", "A", "A"]]
        dictionary = ["aaa", "aaaa", "aaaaa", "aaaaaa", "aaaaaaa"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["AAA", "AAAA", "AAAAA", "AAAAAA", "AAAAAAA"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)
    
    def test_mixed_case_letters(self):
        """Test Frame: Grid with mixed case letters"""
        grid = [["A", "b", "C"], ["d", "E", "f"], ["G", "h", "I"]]
        dictionary = ["abc", "def", "ghi", "adg", "beh", "cfi"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.find_words()
        expected = ["ABC", "DEF", "GHI", "ADG", "BEH", "CFI"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

if __name__ == '__main__':
    unittest.main()

