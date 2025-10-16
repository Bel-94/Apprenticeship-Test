# Question 6 — How To Use Git on a Team Project

---

## Workflow 

1. **Clone the central repo**  

```bash
git clone git@github.com:yourname/repo.git
```

2. **Create a feature branch for each task**

```bash
git checkout -b feat/my-feature
```

3. **Commit often with clear messages**

```bash
git add .
git commit -m "feat: add revenue calc and tests"
```

4. **Push the branch**

```bash
git push origin feat/my-feature
```

5. **Open a Pull Request (PR)**
- Describe the change and link any issue/ticket.

6. **Request reviews and address feedback**
- Make follow-up commits as needed.

7. **After approvals, merge and delete branch**
- Merge commits per team policy.

---

# One Common Git Command I Use Often

```bash
git status
```

- To see staged/unstaged changes and the current branch.

---

# One Problem I have faced using Git and how I sovled it

## Problem
Merge conflicts when multiple people modify the same file (e.g., README or a shared constants file).

## Solution
- Recreated the conflict locally using `git pull` and resolved manually by editing the conflict markers.  
- Ran tests, added the resolved files:

```bash
git add .
git commit -m "chore: resolve merge conflict in README"
git push
```

# To Avoid Future Conflicts

- Communicate through issues/PR descriptions
- Split responsibilities
- Use small, frequent PRs
- Rebase regularly on `main` before opening PR
