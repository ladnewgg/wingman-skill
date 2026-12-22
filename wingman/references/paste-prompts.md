# Prompts to paste into the runner

The runner keeps every line you send until its context is summarised, and copies many of them into briefs. So the prompt carries only what changes its behaviour. The reasons, the evidence and the doubts stay in your conversation with the user.

## Shape

1. **First line: the action and its scope.** "Add...", "Before the freeze...", "This replaces the previous rules on...".
2. **Bullets, one rule each**, in the imperative, with the number, path, model or name that makes it checkable.
3. **Limit and stopping point** for anything open-ended.
4. **Where it goes**: who to pass it on to, and which file to write it in so that it survives a restart.

Usually 3 to 10 lines. Longer means it should be a file that the prompt points to, or two decisions that the user should take separately.

## Cut

- why the rule exists, unless the runner needs it to handle cases you did not foresee;
- what it already knows, or can read in a file: give the path;
- politeness, context about your conversation, "as discussed";
- several options: decide with the user first, then send one.

## Around the block

Before it, tell the user in a sentence what it will change. After it, the cost or side effect, and what they should see if it worked. Put nothing in the block that is meant for them. Leave no placeholder: they paste it as it is.

## Examples

A correction while work is under way:

```
For the explorer, pass on now: let the current test finish, then write answer 001,
even partial, and send it back.
- Then 10 minutes at most per non-blocking question, likely cases first.
- Confirm to me when the lead has received answer 001.
```

A new standing rule:

```
For each package of phase 3b: before coding, the manager lists the open points of
the spec that affect it, and sends in one go those that change what it builds.
- The delivery report lists each provisional behaviour that remains.
- The review checks that a question was asked for those that matter.
Add it to RULES.md.
```

A clean stop:

```
I am going to restart Claude Code. Launch no new agent. When the current ones have
finished, commit the work, update docs/HANDOFF.md, then tell me I can restart.
```
