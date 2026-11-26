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

## Lab report

- [Reflective note](docs/REFLECTION.md): what caused the merge conflict, how it was resolved, and what I learned about distributed version control
- [Full terminal log](docs/git_terminal_log.txt) of every command run
- Screenshots: [01](docs/screenshots/01_init_commit_push.png), [02](docs/screenshots/02_feature_power_branch.png), [03](docs/screenshots/03_feature_modulo_branch.png), [04](docs/screenshots/04_merge_power_into_main.png), [05](docs/screenshots/05a_second_clone_push.png), [05](docs/screenshots/05b_git_pull.png), [06](docs/screenshots/06_merge_conflict.png), [07](docs/screenshots/07_conflict_markers_diff.png), [08](docs/screenshots/08_conflict_resolved.png), [09](docs/screenshots/09_final_history_push.png), [10](docs/screenshots/10_github_repo.png), [11](docs/screenshots/11_github_commits.png), [12](docs/screenshots/12_github_network_graph.png), [13](docs/screenshots/13_github_actions_ci.png)
