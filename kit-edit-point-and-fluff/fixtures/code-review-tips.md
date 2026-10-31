---
reader: A developer six months into their first job, asked to review teammates' pull requests for the first time and worried about sounding either rude or useless.
outline: |
  ## Read the description first - skim line: know what the change is for before you read a line of it.
  ## Comment on the code, not the person - skim line: phrase every comment about what the code does.
  ## Say which comments block - skim line: mark each comment as blocking or not, so the author knows what to fix.
---
# How to review code when you're new

## Read the description first

Code review is one of the most important parts of software engineering. It catches bugs, spreads knowledge, and keeps the codebase healthy. It has been around since the 1970s, when IBM started doing formal inspections. Before you open the diff, read the pull request description and any linked ticket. If you don't know what the change is supposed to do, you can't tell whether it does it. Knowing the goal first is really important. If there's no description, it's fine to ask for one; that's a useful comment in itself.

## Comment on the code, not the person

Write "this loop runs once per user, so it gets slow with large accounts" rather than "you made this slow". The first is about the code and gives a reason; the second is about the author. Everyone has bad days, and remember that the author is a person with feelings too. Questions work well when you're unsure: "what happens here if the list is empty?" Of course, some teams are much more blunt than others, and some senior engineers prefer direct comments, and in some cultures directness is the norm, so it depends.

## Say which comments block

Prefix comments that are optional with "nit:" or "optional:". Anything without a prefix is something you think must change before merging. This way the author knows exactly what to fix. Being clear about what blocks is one of the kindest things a reviewer can do. In summary, marking blocking comments means the author knows what to fix.

## Wrapping up

Reviewing gets easier with practice. You'll make mistakes, and that's okay. The important thing is to start.
