# Random Password Generator

A small, dependency-free Python command line tool for generating secure random passwords. It uses Python's `secrets` module and guarantees at least one character from every enabled category by default.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Use

From this folder, run:

```powershell
python main.py
```

Generate a 32-character password with no ambiguous characters:

```powershell
python main.py --length 32 --exclude-ambiguous
```

Generate five 16-character passwords using letters and digits only:

```powershell
python main.py --length 16 --count 5 --no-symbols
```

Run the test suite:

```powershell
python -m unittest discover -s tests -v
```

## Options

- `--length`, `-l`: password length (default: 20)
- `--count`, `-n`: number of passwords to print (default: 1)
- `--no-uppercase`: omit uppercase letters
- `--no-lowercase`: omit lowercase letters
- `--no-digits`: omit digits
- `--no-symbols`: omit punctuation
- `--exclude-ambiguous`: omit characters that are easy to confuse, such as `I`, `l`, `1`, `O`, and `0`
- `--allow-missing-categories`: allow output without every enabled category represented

Use a unique password for each account and store it in a trusted password manager. The program prints passwords to the terminal, so avoid shared terminals, shell transcripts, and screen recordings when generating a real credential.