# Diagnosis

## Normal or blocked?

| What the user sees | Usually |
|---|---|
| "Waiting for N background agents" | Normal: the runner waits for reports |
| A refused command, then other work | Normal: a hook or rule refused, the agent adapted |
| An agent kills its own script | Normal: it restarts a better version |
| Nothing moves in the browser | Normal if the current step is offline. Check the latest activity |
| A question with choices ("Do you want to proceed?") | **Blocked** until a human answers |
| A login, captcha or verification page | **That tool is blocked.** The rest can go on |
| No activity in any log for more than about 10 minutes, no long command running | **Suspect a stop** |

The model shown at the bottom of the screen is the main session's, even while the user looks at a sub-agent. The script reads the model really used.

## The run stopped: find the first cause

Work back from the last activity of each agent. If all stopped within minutes, the cause is shared (network, machine, usage limit). If only one did, read its last messages.

| Cause already met | How it shows | Remedy |
|---|---|---|
| Network lost | Connection errors at the end of every log | A loop in the runner that relaunches |
| Screen locked | A visible browser stops answering, the rest goes on | Disable the lock on the work machine only |
| Permission prompt | One pending tool call, no result | Avoid the tools that ask, listed in the hand-off |
| Usage limit | A limit message at the end of the log | Automatic continuation, terminal left open |
| Tools fail but the model answers | One network family only (IPv6 without IPv4) | Test each service over IPv4 and IPv6 |
| Hook refuses an allowed command | "denied" with a reason | Read the hooks before promising a permission |

A slow or unstable network looks like a slow agent: measure the connection time before blaming the agent.

Before relaunching: remove the cause, check uncommitted work, check that the restart text names where to resume.

## Restarting the runner

It ends background agents. Prefer a phase boundary. Have the runner stop launching, let the current agents finish, commit and update the hand-off. Afterwards check three things: permission mode, model, and whether the loop is still scheduled.
