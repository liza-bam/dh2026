# Digital Hub, 2026

**Seven years after designing EY's IT support, I rebuilt it with AI agents. The hardest decision was where to leave them out.**

**Role:** UX, Product and Service Designer. Service design and agent architecture.

**Year:** 2026, self-initiated.

## Seven years later

In 2019 I designed Digital Hub, the IT support service for EY's employees (https://sandy.tayts.com/dh.html). Even then it leaned on automation: monitoring that spotted problems early, scripts that fixed laptops on their own, and one standing question for every fix a person made by hand: could a machine do this next time?

In 2026 I went back with a new question: how would I build it today? The journey held up. The tools behind it did not.

Visual: [D19-11] Support paths, 2019.

One incident shows both sides of the service: a bad Visio update.

## A bad update, 2019

Peter opens Visio after an update, and it won't start. Digital Hub has already filed a ticket and sent him a message:

> We noticed that your Visio app crashed.
> We created a problem ticket for this issue. We are working on the solution and will notify you about the updates.
> To continue working in the application use the virtual machine.

He switches to the virtual machine and carries on. Behind the scenes, Digital Hub spots similar tickets and calls in Linda, an engineer. She digs through Nexthink's crash log and traces the problem to the new update. Digital Hub holds the update back while Linda writes the fix, then rolls the fix out to everyone still waiting for the update. None of them ever sees the bug. Last of all, Peter hears back:

> We fixed the problem with your Visio update. You can start working in it now.

Visual: [V19-1] Ticket Trends, Crash bugs and Automated Solutions, 2019.

Visual: [D19-13] A bad update, 2019.

## Why it didn't scale

Every step was expensive to build:

- Four teams and four vendors, with every agreement renegotiated again and again.
- Every integration written by hand.
- Every new case meant a new script.

In the end, manual support was cheaper.

## What's different now

- **Platforms ship their own agents.** ServiceNow, Nexthink, SAP Ariba and Microsoft Defender come with them, so I connect agents instead of building them.
- **Standard connectors.** Agents reach other systems without custom integrations.
- **Agents have identities, like employees.** With Microsoft Entra Agent ID, access is agreed once.
- **Small models are cheap.** About $300 a month for 10,000 employees.

So I kept the journey and added one rule: use AI only where a step needs a decision.

## The same journey, 2026

Peter gets the same two messages; only the workaround is now Visio in the browser. Everything in between changes. The work Linda did by hand now runs on its own: ServiceNow's agent reads the same crash data and similar tickets, finds the cause and drafts the fix. Linda gets a single question with the answer ready, checks it and says yes or no. The work is gone; the decision is still hers. Seven steps shrink to three.

People touch the 2026 flow only three times: Peter opens Visio in the browser, Linda approves the fix, and Peter rates the result. Linda's approval is the human in the loop: nothing changes in any system until she says yes. Peter's rating is feedback.

Visual: [D26-17] A bad update, 2026.

## What I designed

The platforms are the building blocks; the journey is the design. Its first rule: people do as little as possible. I designed every step from the employee's side, so that for them, problems simply sort themselves out.

That meant deciding:

- who owns the case at each stage, so nothing falls between teams;
- what each step writes to the record, so nobody asks Peter the same thing twice;
- where a rule decides, where an agent decides and where an engineer decides;
- what Peter sees, and when.

In this journey, AI appears in just two places: the Software agent, which talks to Peter and links related incidents, and ServiceNow's problem agent, which prepares the analysis for Linda. Anything that changes a system runs as a fixed, predictable flow. Across all ten journeys, six run as fixed flows and four need agents.

Visual: [D26-9] Six and four.

Visual: [D26-2] Architecture.

Every step, system and source is in the technical document: https://claude.ai/artifact/CS5DidDxcR4oQ1qnekNmPY

<small>Model costs are measured in the demo or assumed. Platform capabilities checked against ServiceNow, Nexthink, Microsoft, Moveworks and Salesforce in November 2026. Gartner expects over 40% of agentic AI projects to be canceled by the end of 2027 and warns against "agent washing".</small>
