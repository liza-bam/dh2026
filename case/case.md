## 2019: the problem and my service

EY's people work to tight client deadlines, yet one IT issue meant three or more support channels, over 30% of cases lost between teams, and the same checks again and again. In 2019 I led a team of seven to design Digital Hub, EY's IT support service: one app for every IT issue, live status on every request, and support that fixes problems before people notice them. Every script and every integration had to be written by hand, though, so manual support stayed cheaper.

Visual: [D19-11] Support paths, 2019.

## 2026: how I would solve it now

Today the platforms ship their own agents and connect through standard connectors, so I went back and asked how I would build Digital Hub now. My answer starts with one question for every request: does solving it need a decision? Requests that don't run as fixed flows. Requests that do go to small agents, one per domain, each with its own tools and limits. Anything risky waits for a person's yes.

Visual: [D26-9] Six and four.

Visual: [D26-2] Architecture.

## One example: a bad update

Peter's Visio crashes after an update. In 2019 Linda, the engineer, searched the crash log for the cause and wrote the fix by hand. In 2026 ServiceNow's agent does both, and Linda only says yes or no: her yes is the human in the loop.

Visual: [V19-1] Ticket Trends, Crash bugs and Automated Solutions, 2019.

Visual: [D19-13] A bad update, 2019.

Visual: [D26-17] A bad update, 2026.

Every step, system and source is in the technical document: https://claude.ai/artifact/CS5DidDxcR4oQ1qnekNmPY
