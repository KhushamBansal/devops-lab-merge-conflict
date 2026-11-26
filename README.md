# Smart Calculator

A small command-line calculator written in Python, built to practise the Git
and GitHub workflow for the UCS745 Cloud and DevOps lab: branching, committing,
pushing, pulling, merging, and resolving a merge conflict.

## Features

Supported operations: `+` (add), `-` (subtract), `*` (multiply), `/` (divide), `^` (power), `%` (modulo)

- Works in one-shot mode or in an interactive prompt
- Integer results are printed without a trailing `.0`
- Friendly error for division by zero and for unknown operators

## Usage

```bash
python3 calculator.py 12 / 4     # prints 3
python3 calculator.py            # interactive mode, type q to quit
```

## Running the tests

```bash
python3 -m unittest discover -s tests -v
```
