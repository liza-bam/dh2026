## A bad update

Peter's Visio crashes after an update. The service I designed in 2019 caught it and kept him working, but Linda, an engineer, still had to fix it by hand.

Visual: [V19-1] Ticket Trends, Crash bugs and Automated Solutions, 2019.

## 2019: the service

EY's people work to tight client deadlines, yet one IT issue meant three or more support channels, over 30% of cases lost between teams, and the same checks again and again. I led a team of seven to design Digital Hub: one app for every IT issue, live status on every request, and support that fixes problems before people notice them. Every script and every integration was written by hand, though, so manual support stayed cheaper.

Visual: [D19-13] A bad update, 2019.

## 2026: one question

Platforms now ship their own agents and connect through standard connectors, so I asked how I would build Digital Hub today. Every request gets one question: does solving it need a decision? Requests that don't run as fixed flows. Requests that do go to small agents, one per domain, each with its own tools and limits. Anything risky waits for a person's yes.

Visual: [D26-9] Six and four.

## 2026: the same crash

Visual: [D26-17] A bad update, 2026.

What changed, by the numbers on both boards:

1. **The workaround.** A virtual machine became Visio in the browser.
2. **Finding the cause.** Linda searched the crash log by hand. Now ServiceNow's agent finds it.
3. **Writing the fix.** Linda wrote it by hand. Now the agent writes it, and Linda only says yes or no. Her yes is the human in the loop: no system changes without it.
4. **Holding the update.** Digital Hub held it. Now Cloud Update pauses it and Intune changes the settings, both after her yes.
5. **The middle message.** "Update held, fix underway" is gone: Peter gets two messages instead of three.

See more: [D26-2] [D19-11]

Every step, system and source is in the technical document: https://claude.ai/artifact/CS5DidDxcR4oQ1qnekNmPY
