# Digital Hub, 2026

**Seven years after designing EY's IT support, I rebuilt it with AI agents. The hardest part was deciding where to leave them out.**

**Role:** UX, Product and Service Designer. **Year:** 2026, self-initiated.

## Seven years later

In 2019 I designed Digital Hub, EY's IT support service (https://sandy.tayts.com/dh.html). In 2026 I asked how I would build it today. The journey held up; the tools behind it did not. One incident tells the story: a bad Visio update.

Visual: [D19-11] Support paths, 2019.

## 2019

Peter's Visio won't start after an update. Digital Hub files a ticket and messages him:

> We noticed that your Visio app crashed.
> We created a problem ticket for this issue. We are working on the solution and will notify you about the updates.
> To continue working in the application use the virtual machine.

Behind the scenes, Linda, an engineer, digs through the crash log, finds the bad update and writes a fix. Digital Hub holds the update, rolls the fix out to everyone else, and finally tells Peter:

> We fixed the problem with your Visio update. You can start working in it now.

It worked, but every integration and every script was built by hand, and manual support stayed cheaper.

Visual: [V19-1] Ticket Trends, Crash bugs and Automated Solutions, 2019.

Visual: [D19-13] A bad update, 2019.

## 2026

Platforms now ship their own agents, plug into each other through standard connectors, and cost about $300 a month for 10,000 employees. So I kept the journey and added one rule: AI only where a step needs a decision.

Peter gets the same two messages, with Visio in the browser as the workaround. ServiceNow's agent does Linda's search and drafts her fix; she reviews it and says yes or no. Seven steps become three, and people touch the flow only three times: Peter switches to the browser, Linda approves, Peter rates the fix. Linda's yes is the human in the loop: nothing changes in any system without it.

Visual: [D26-17] A bad update, 2026.

## What I designed

The journey, seen from the employee's side: people do as little as possible, and problems sort themselves out. I decided who owns each stage, what goes on the record, what Peter sees and when, and where a rule, an agent or an engineer makes the call. Across ten journeys, six run as fixed flows and four need agents.

Visual: [D26-9] Six and four.

Visual: [D26-2] Architecture.

Every step, system and source: https://claude.ai/artifact/CS5DidDxcR4oQ1qnekNmPY

<small>Model costs measured in the demo or assumed. Platform features checked in November 2026.</small>
