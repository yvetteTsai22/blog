---
layout: post
title: "What a Software Factory Can't Build: The Accounts, the Approvals, and the First Real Run"
subtitle: "The factory wrote the Slack client. Someone still had to give it a Slack."
author: yvetteTsai
description: "A software factory turns tickets into reviewed PRs. What it can't do: create the accounts, pass the approvals, and run the end-to-end checks the code needs."
category: agents
image: https://images.unsplash.com/photo-1777383975764-bec6f5cabf00?q=80&w=2670&auto=format&fit=crop
optimized_image: >-
  https://images.unsplash.com/photo-1777383975764-bec6f5cabf00?q=80&w=800&auto=format&fit=crop
date: 2026-12-17 15:50:54 +0000
slug: software-factory-environment-still-needs-humans
tags:
  - ai-agents
  - rate-limiting
---
A software factory, as we run it, is a pipeline of coding agents. A person writes a ticket. The factory picks it up, writes the code and the tests, and opens a PR. A person reviews the PR, and only then does it merge.

![The factory loop: a person writes the ticket, the factory writes code and tests and opens a PR, a person reviews it, then it merges]({{ site.baseurl }}/assets/img/software-factory-environment-still-needs-humans/factory-loop.svg)

We used it to build an update bot for project status updates. On the day before a project's update day, the bot drafts a status page from the project's Slack channels. Then it sends the project lead a direct message with a link. On the update day, it chases the lead if the page is still unchecked. When the lead ticks "Checked", it posts the update to Slack.

![What the update bot does: draft a status page, DM the project lead, chase if unchecked, the lead ticks Checked, post the update to Slack]({{ site.baseurl }}/assets/img/software-factory-environment-still-needs-humans/update-bot-flow.svg)

The factory wrote almost all of that code, with tests, and the tests passed. Then it was time to run the bot for real, and the setup ticket opened with one line: "Built by: people. Not for the factory: no code, no PR."

That line is a fair definition of what a software factory can't do. It automates code. It does not automate the environment the code runs in: the accounts, the permissions, the money, the approvals, and the first run against the real thing. Those still need a person. I spent more of my time there than anywhere else.

We're not the only ones who hit this line. [Devin's docs](https://docs.devin.ai/onboard-devin/repo-setup) say it can infer your tools and dependencies, "but it cannot discover your credentials." [GitHub's coding agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) can't get past branch protection until an admin grants it a bypass. [OpenAI's Codex cloud](https://learn.chatgpt.com/docs/cloud/internet-access) and [Stripe's Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) both keep the agent away from the internet or production, so someone else decides what it can reach.

The boldest version, [StrongDM's software factory](https://factory.strongdm.ai/), skips human code review entirely. But to test without rate limits or API costs, it built its own clones of Slack, Okta and Jira. Someone still had to build the environment. They just built a fake one.

Code was never most of the job anyway. In [Atlassian's 2025 State of DevEx report](https://www.atlassian.com/blog/developer/developer-experience-report-2025), developers said they spend about 16% of their time coding. A factory speeds up that 16%. The rest is still there.

## The environment runs on someone's identity

Here is what the ticket asked for before one local run could work:

- a Slack app with a bot token, installed in a workspace we could test in
- bot scopes to post messages, open DMs, and read channel history and the channel list
- a test channel, with the bot invited
- a Notion integration and its token, with the databases and the settings page shared with it
- an Anthropic API key, with a spend limit
- one or two test projects in the registry, with me as the updater

<!-- gl:keep -->None of this is hard.<!-- /gl:keep --> <!-- gl:keep -->All of it needs someone's account.<!-- /gl:keep --> Slack issues a token to a person. Only someone with the right to grant a scope can grant it. <!-- gl:keep -->A spend limit is a promise about whose money this is.<!-- /gl:keep -->

Two items were decisions. Do we test in the company workspace with a private channel, or in a separate test workspace? Which model do we use? The factory can list the options. Someone still has to choose.

The factory wrote the code that calls Slack. <!-- gl:keep -->It could not give that code a Slack to call.<!-- /gl:keep -->

## Approvals are gates

Some items waited on other people: a workspace admin's approval, a read-only account from another team, a manager's go-ahead before any cloud work, a data-protection screening before any real personal data.

Do we really need an admin to approve a bot before it joins the workspace? Yes. The bot reads channel history and sends messages as the company. Do we need a go-ahead before cloud work? Yes, because someone pays for it. Do we need a data-protection check? Yes, because the data belongs to real people. These gates are slow on purpose. They are there to protect someone.

Gates like these are not always slow. As I put it to myself afterwards: "Approval from an admin usually doesn't block. But in a big company it might block a lot, and once it's blocked, you can't continue."

A gate is different from a slow task. A slow task still moves. <!-- gl:keep -->A gate is binary: until it opens, nothing behind it starts, and no agent can work around it.<!-- /gl:keep --> In a small team, the gate opens in minutes. In a big one, it can be the whole schedule.

<!-- gl:keep -->So part of a factory's throughput is set by the org chart.<!-- /gl:keep -->

## A software factory's tests can't see the environment

The last part of the ticket was a list of first-run checks:

- Run the reminder stage the day before a test project's update day. A test status page appears, and I get a `[TEST]` DM with a dated link.
- Run the chase stage on the update day with the page unchecked. I get the chase DM.
- Tick "Checked", run publishing. Posts appear only in the test channel.
- Turn the stop switch on. Any stage does nothing.
- Every action is in the action log.

This end-to-end loop is where most of my time went. Partly because each check needs someone to look at Slack and Notion and confirm what happened. Partly because of the problems you only find by running it.

The first one found me on the reminder stage.

The CLI exited with 0. Then Slack sent me a direct message:

```
SlackApiError: The request to the Slack API failed. (url: https://slack.com/api/conversations.list)
The server responded with: {'ok': False, 'error': 'ratelimited'}
```

The Status pages database was empty. No status page, no reminder.

So what went wrong? Every test had been green. The unit tests ran against a fake Slack with a handful of channels. The real workspace had more than a thousand. To find one source channel by name, the reminder stage paged through `conversations.list` with no page size set. Slack returned small pages, and the lookup ran out of calls before it found the channel. Publishing and chasing read channels the same way.

<!-- gl:keep -->Unit tests would never have found this.<!-- /gl:keep --> <!-- gl:keep -->A mock removes exactly the thing that broke: the size of a real workspace.<!-- /gl:keep -->

> **Rule:** A factory proves its work with tests, and a test swaps the real world for a fake one. If you only trust the tests, you never see the environment. Someone has to run the code against the real thing.

I've written before about [what AI reviewers could not see]({{ site.baseurl }}/what-ai-reviewers-could-not-see/). This is the same gap, one step later, at the first run.

## The loop

This is the moment where a person matters most. The tests said everything was fine. Only someone who ran the bot against the real workspace could see that it wasn't.

The fix itself was small: ask Slack for bigger pages, and wait and retry when Slack says slow down. One part of it came from no test at all. Don't cache channel IDs between runs, because people rename channels. That comes from knowing how people use that workspace.

I wrote it up as a ticket, and the factory did the rework. Then I ran the checks again.

That is the loop. The factory builds. A person runs the result against the real environment, finds what the tests could not, and writes the next ticket. The factory reworks it. The person checks again. The factory does the building. The person does the verifying and asks for rework.

## The split

So this is where I've landed, for now. I'm not sure the picture is complete yet.

A software factory is not a cure-all. It is very good at code: give it a clear ticket and it delivers a PR. But code is not a running system. The accounts, the scopes, the spend limit, the choices, the approvals, and the first run against a workspace with a thousand channels all still need a person.

So the world where engineers can retire, or where nobody needs an engineer at all, is still some distance away. The gap is real, but it is getting smaller. [Before the first ticket]({{ site.baseurl }}/greenfield-repo-for-coding-agents/), we decided what the agent should not decide. Each loop like this one turns a little more of what a person found into a ticket the factory can take.

<!-- gl:keep -->Tests tell you the code works. Only a real run tells you the system does.<!-- /gl:keep -->
