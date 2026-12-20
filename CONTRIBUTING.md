# How we change this website

Everything in this repository is public the moment it reaches `main`. These rules make sure a
person has seen each change before that happens. They are the same rules the game's own
repository follows.

## The short version

1. **Every change starts from an issue.** The issue says why, what, and how we will know it is
   done.
2. **Every change goes through a pull request** that closes its issue. Nobody pushes to `main`.
   The only exception is the job that refreshes `data/progress.json`.
3. **One issue, one pull request, small.** If a pull request covers more than one issue, its
   description lists each of them.
4. **A person approves before the merge.** Work prepared by an AI assistant is always reviewed by
   a person, and the assistant merges only when that person says so.
5. **One commit on `main` per pull request**, with the pull request's title.

## Titles

Pull requests and commits are named `type(scope): what it does`: in English, lower case after the
colon, no full stop, at most 72 characters.

| Type | When |
|---|---|
| `feat` | Something a visitor can now see or do |
| `fix` | Something wrong now works |
| `docs` | Documents only |
| `chore`, `ci` | Housekeeping, settings, the scheduled job |

Scopes: `page`, `roadmap`, `search`, `repo`.

Example: `fix(page): say that the game is also for secondary school`.

## What never goes in

- Names of people, pupils or schools, and e-mail addresses. Commits carry the project's name, not
  a person's.
- Anything copied from the game's private repository. The only things that cross are the ones
  `tools/update_progress.py` reads: how many steps each stage has, and the public notes.
- Cookies or adverts. Anything that sends data about visitors somewhere else needs its own issue
  first, and the footer must say what it does.
- Promises of dates, or anything that is not true today. Texts are for teachers and families, in
  plain words.
- A build step. The files are served as they are.

## Still open

Three points are not decided yet (issue #3). Until they are, the rules above are kept by
agreement:

- a rule on `main` that makes GitHub refuse a direct push, while the scheduled job can still
  publish;
- who approves while one person works from one account;
- how commits merged on GitHub keep the project's name.
