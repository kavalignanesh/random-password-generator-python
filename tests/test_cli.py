import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from main import main


class CommandLineTests(unittest.TestCase):
    def test_count_prints_numbered_passwords_of_requested_length(self):
        output = io.StringIO()
        with redirect_stdout(output):
            status = main(["--length", "12", "--count", "3", "--no-symbols"])

        self.assertEqual(status, 0)
        lines = output.getvalue().splitlines()
        self.assertEqual(len(lines), 3)
        for index, line in enumerate(lines, start=1):
            prefix, password = line.split(": ", 1)
            self.assertEqual(prefix, str(index))
            self.assertEqual(len(password), 12)

    def test_count_must_be_positive(self):
        errors = io.StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as result:
            main(["--count", "0"])

        self.assertEqual(result.exception.code, 2)
        self.assertIn("--count must be at least 1", errors.getvalue())

    def test_length_must_fit_enabled_categories(self):
        errors = io.StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as result:
            main(["--length", "3"])

        self.assertEqual(result.exception.code, 2)
        self.assertIn("length must be at least 4", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
