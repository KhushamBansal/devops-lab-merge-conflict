# Reflective note - merge conflict

## What caused the conflict

I created `feature/power` and `feature/modulo` from the same commit on `main` (`29b09c0`) and made each branch add one new operator. In this program, adding an operator always touches the same "registration points": a new function placed right after `divide()`, the one-line `OPERATIONS` dictionary, and the one-line list of supported operations in the README. So both branches edited the same lines in different ways.

Merging `feature/power` into `main` first worked without problems, because `main` had not changed since the branch was created. That merge changed the registration lines on `main`. When I then ran `git merge feature/modulo`, Git did a three-way merge. It compared three versions of each file: the common ancestor (`29b09c0`), our side (`main`, which now had `^`), and their side (`feature/modulo`, which had `%`). In those hunks both sides had changed the same lines compared with the ancestor. Git cannot know whether I wanted one version, the other, or both, so it stopped with `CONFLICT (content)` in `README.md` and `calculator.py` and left the repository in the MERGING state. The new file `tests/test_modulo.py` existed on only one side, so Git merged and staged it automatically. That showed me that Git decides conflicts hunk by hunk, not for the whole branch at once.

## How I resolved it

1. `git status` listed the two files as *both modified* under "Unmerged paths". `git diff --name-only --diff-filter=U` gave the same list, and `git log --merge --oneline` showed the two commits (`99b3215` and `0e20216`) that caused it.
2. `git diff` showed the combined diff. The lines between `<<<<<<< HEAD` and `=======` were the version already on `main` (power). The lines between `=======` and `>>>>>>> feature/modulo` were the incoming version (modulo).
3. I decided that this conflict was not a real disagreement. Both features were wanted, so neither "ours" nor "theirs" was the correct answer: `git checkout --ours` or `--theirs` would have silently dropped a feature. In the editor I kept both functions, wrote one `OPERATIONS` line that contains both `"^": power` and `"%": modulo`, wrote a README line that lists both operators, and deleted all the markers.
4. I checked with `grep` that no `<<<<<<<`, `=======` or `>>>>>>>` lines were left. I looked at `git diff` again: the new combined line appears as `++`, which means it differs from both parents. I ran the tests, and all 12 passed, including the power and modulo tests from both branches.
5. `git add calculator.py README.md` marked the files as resolved, `git status` reported "All conflicts fixed but you are still merging", and `git commit --no-edit` created merge commit `862f8bd` with two parents. After `git push origin main`, GitHub Actions ran the tests again on the merged code and they passed.

## What I learned about distributed version control

- **Every clone is a complete repository.** The second clone had the full history, made a commit and pushed it. My first clone knew nothing about that commit until `git pull`, which is a fetch followed by a merge (here a fast-forward). Nothing is locked on a central server. Integration happens when work is pulled or merged, and that is where conflicts show up.
- **A conflict is a safe stop, not an error.** Git never quietly picks one side when two branches change the same lines. Nothing was committed until I decided, and `git merge --abort` would have returned the repository to exactly where it was before the merge.
- **Git merges text, not meaning.** The two features were logically independent but still conflicted because they met at the same line. Merging `main` into a feature branch often, or rebasing it (`git rebase main`), would have shown the conflict earlier, inside the feature branch. A rebase would also give a linear history. I used a merge because it records explicitly when each branch was integrated.
- **A resolution is new code and has to be tested.** The resolved version existed in neither branch. Running the tests before committing, and CI after pushing, confirmed that the combined code works.
- **Small commits with clear messages make conflicts easier.** Because each branch had one focused commit, `git log --merge` and `git diff` made it obvious what each side intended, and the resolution took a few minutes.
