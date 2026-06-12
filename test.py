import unittest

import actorname
import actorname.english


class TestName(unittest.TestCase):

    def test_works(self):
        self.assertIn(actorname.name(), actorname.english.names)

    def test_alias(self):
        self.assertIs(actorname.name, actorname.Name)

    def test_len(self):
        for l in range(4, 10):
            self.assertLessEqual(len(actorname.name(l)), l)


class TestGenerate(unittest.TestCase):

    def test_works(self):
        target = actorname.Generate()
        self.assertTrue(target.islower())
        self.assertEqual(len(target.split("-")), 2)

    def test_words_and_separator(self):
        for words in range(1, 6):
            target = actorname.Generate(words, ":")
            self.assertEqual(len(target.split(":")), words)

    def test_letters(self):
        for l in range(4, 10):
            for word in actorname.Generate(4, "-", l).split("-"):
                self.assertLessEqual(len(word), l)

    def test_alias(self):
        self.assertIs(actorname.generate, actorname.Generate)


if __name__ == '__main__':
    unittest.main()
