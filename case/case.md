# Digital Hub, 2026

**IT support with AI agents. The first decision was where not to use them.**

**Role:** UX, product and service designer. Service design, agent architecture.

**Year:** 2026, my own project.

## Seven years later

In 2019 I designed Digital Hub, EY's IT support service (https://sandy.tayts.com/dh.html). Its support paths already used AI: monitoring, self-healing scripts, and a check on every manual fix: can it be automated? Seven years later I went back and asked: how would I build it today? The journey held up. Only the tools behind it changed.

Visual: [D19-11] Support paths, 2019.

One case runs through both halves of this diagram: a bad Visio update.

## A bad update, 2019

Peter opens Visio after an update, and it won't start. Digital Hub files a ticket and sends him one message:

> We noticed that your Visio app crashed.
> We created a problem ticket for this issue. We are working on the solution and will notify you about the updates.
> To continue working in the application use the virtual machine.

He opens Visio on the virtual machine and keeps working. Behind the scenes Digital Hub finds similar tickets and calls in Linda, an engineer. She searches Nexthink's crash log by hand and finds the cause: the new update. Digital Hub holds the update back, Linda writes the fix, and Digital Hub runs it for everyone who was due the update. They never see the bug. Then Peter gets the second message:

> We fixed the problem with your Visio update. You can start working in it now.

Visual: [V19-1] Ticket Trends, Crash bugs and Automated Solutions, 2019.

Visual: [D19-13] A bad update, 2019.

## Why it was hard

- Four teams and four vendors, and every agreement negotiated again and again.
- Every integration written by hand.
- Every new case a new script.

It cost so much that manual support was cheaper.

## What changed

- **Platforms ship their own agents.** ServiceNow, Nexthink, SAP Ariba and Microsoft Defender: connected, not built.
- **Standard connectors.** Agents reach the systems without hand-written integrations.
- **Agents get identities, like employees.** Microsoft Entra Agent ID: access is agreed once.
- **Small models are cheap.** About $300 a month for 10,000 employees.

One rule is new in 2026: AI only where a step needs a decision.

## The same journey, 2026

Peter gets the same two messages, with Visio in the browser in place of the virtual machine. In between, the work Linda did by hand runs by itself. ServiceNow's agent reads the same crash data and the similar tickets, finds the cause and writes the fix. Linda gets one question with the answer ready, checks it and says yes or no. The work is gone; the decision stays with her. Seven steps become three.

People touch the 2026 flow three times: Peter opens Visio in the browser, Linda approves the fix, and Peter rates the result. Only Linda's yes is a human in the loop: nothing changes a system until she approves it. Peter's rating is feedback.

Visual: [D26-17] A bad update, 2026.

## What I designed

The platforms are the parts. The journey is the design, and its first rule is that people do as little as possible. Everything is seen from the employee's side: for them, it just sorts itself out.

What that takes:

- who owns the case at each stage, so nothing is lost between teams;
- what goes into the record at each step, so nobody asks Peter twice;
- where a rule decides, where an agent decides and where an engineer decides;
- what Peter sees, and when.

In this journey AI sits in two places: the Software agent, which talks to Peter and links the incidents, and ServiceNow's problem agent, which prepares the analysis for Linda. Everything that changes a system runs as a fixed flow. Across the ten journeys, six run as fixed flows and four need agents.

Visual: [D26-9] Six and four.

Visual: [D26-2] Architecture.

Technical document, with every step, system and source: https://claude.ai/artifact/CS5DidDxcR4oQ1qnekNmPY

<small>Model costs measured in the demo or assumed. Logic checked against ServiceNow, Nexthink, Microsoft, Moveworks and Salesforce in November 2026. Gartner expects over 40% of agentic AI projects to be canceled by the end of 2027 and warns about "agent washing". Digital Hub uses an agent only where a flow cannot do the job.</small>
