---
reader: A backend engineer at a 200-person company whose team has just been told it is moving to a monorepo next quarter, and who doubts it will help.
---
# Why we're moving to a monorepo

Starting in Q1, every service will live in one repository. This is a big change, and we know change is hard. But it's the right call, and here's why.

## Dependencies stop drifting

Today we have 41 repos, and 30 of them pin a different version of our shared auth library. When we patched the session bug in March, it took six weeks to roll the fix out everywhere. In a monorepo, there is one version of everything. You change the library and every caller is updated in the same commit.

## Refactors get easy

Want to rename a field in the user API? Right now that's a cross-team project with a migration plan. In a monorepo it's one pull request. Google, Meta and Uber all use monorepos, and they ship faster than anyone.

## CI will be faster

We're adopting Bazel, which only rebuilds what changed. Builds will be faster than they are today, not slower.

## What this means for you

Nothing changes about how you work day to day. You'll still own your service, review your own code and deploy on your own schedule. The platform team will handle the migration. All you need to do is stop merging to your old repo on January 15.

Monorepos are simply how modern engineering works. We're excited, and we think you will be too once you see it.
