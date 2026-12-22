# wingman

A Claude Code skill for the session you keep beside a big automated job. The job runs in one session, which must keep its context small. The wingman sits in another one: it watches read-only, explains, catches problems, suggests improvements, and, when the run really has to change, writes the text for you to paste.

## Install

Copy or symlink `wingman/` into `~/.claude/skills/`. The status script needs Python 3.9 or later.

## Use

Open a second session in the same project, then:

- "Be my wingman on the session next door."
- "Is this message normal?" (with a screenshot)
- "Why did it stop last night, and how do we avoid it?"
- "Which agents are running, on which models?"

`wingman/scripts/run-status.py <project folder>` also works alone. It reads Claude Code's local logs, whose format is internal and may change.

## Works with

- [night-shift](https://github.com/ladnewgg/night-shift-skill): prepares and drives the long run.
- [live-explorer](https://github.com/ladnewgg/live-explorer-skill): one agent owns the live system, the others ask it questions.

## Status

Drawn from two days of doing this by hand beside a real multi-agent project. The packaged skill itself is new.
