import string
from itertools import product
import unittest

from password_generator import AMBIGUOUS_CHARACTERS, generate_password


class GeneratePasswordTests(unittest.TestCase):
    def test_default_password_has_requested_length_and_each_category(self):
        password = generate_password(24)
        self.assertEqual(len(password), 24)
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))
        self.assertTrue(any(char in string.punctuation for char in password))

    def test_only_enabled_categories_are_used(self):
        password = generate_password(
            16, use_uppercase=False, use_lowercase=False, use_symbols=False
        )
        self.assertEqual(len(password), 16)
        self.assertTrue(any(char in string.digits for char in password))
        self.assertTrue(all(char in string.digits for char in password))

    def test_excludes_ambiguous_characters(self):
        password = generate_password(64, exclude_ambiguous=True)
        self.assertTrue(AMBIGUOUS_CHARACTERS.isdisjoint(password))

    def test_length_must_fit_required_categories(self):
        with self.assertRaisesRegex(ValueError, "at least 4"):
            generate_password(3)

    def test_at_least_one_category_must_be_enabled(self):
        with self.assertRaisesRegex(ValueError, "at least one"):
            generate_password(10, use_uppercase=False, use_lowercase=False, use_digits=False, use_symbols=False)

    def test_length_must_be_positive_integer(self):
        for length in (0, -1, 1.5, True):
            with self.subTest(length=length):
                with self.assertRaisesRegex(ValueError, "positive integer"):
                    generate_password(length)

    def test_each_enabled_category_is_present_for_all_combinations(self):
        categories = (string.ascii_uppercase, string.ascii_lowercase, string.digits, string.punctuation)
        for enabled in product((False, True), repeat=4):
            if not any(enabled):
                continue
            with self.subTest(enabled=enabled):
                password = generate_password(
                    12,
                    use_uppercase=enabled[0],
                    use_lowercase=enabled[1],
                    use_digits=enabled[2],
                    use_symbols=enabled[3],
                )
                allowed = "".join(chars for chars, active in zip(categories, enabled) if active)
                self.assertTrue(all(char in allowed for char in password))
                for chars, active in zip(categories, enabled):
                    if active:
                        self.assertTrue(any(char in chars for char in password))

    def test_categories_need_not_all_appear_when_requested(self):
        password = generate_password(1, require_each=False)
        self.assertEqual(len(password), 1)


if __name__ == "__main__":
    unittest.main()