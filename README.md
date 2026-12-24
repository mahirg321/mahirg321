<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Mahir Galoriya, Lead QA Engineer. I build the QA function, not only the tests.">
</p>

I lead quality for AI SaaS products. That means the test strategy, the automation frameworks, the
CI gates that stop a bad build, and the checks on what the AI itself returns. Over 8+ years I have
run QA for a portfolio of 15+ AI SaaS products and for platforms in healthcare, video surveillance
and banking.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/tiles-dark.svg">
    <img src="assets/tiles-light.svg" width="100%" alt="8+ years in quality engineering. 15+ AI SaaS products led as Head of QA. 147 automated tests in three public product suites. 4,100+ hours on Upwork with 100% Job Success.">
  </picture>
</p>

## Products I have tested and automated

Three live AI SaaS products. Each one has a public suite written in a different design, so the
three styles can be read side by side.

| Product | What it does | Suite | Tests | Checks on every push |
| --- | --- | --- | :---: | --- |
| [Mani AI](https://maniai.com/) | Turns a brand's website into UGC-style videos and ads, ready to schedule and publish | [Screenplay pattern](https://github.com/mahirg321/maniai-screenplay-e2e) | 52 | [![e2e](https://github.com/mahirg321/maniai-screenplay-e2e/actions/workflows/e2e.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/maniai-screenplay-e2e/actions/workflows/e2e.yml) |
| [FairStack](https://fairstack.ai/) | One studio for AI images, video, voice and music, priced per generation with the cost shown first | [BDD with Gherkin](https://github.com/mahirg321/fairstack-bdd-automation) | 44 | [![BDD](https://github.com/mahirg321/fairstack-bdd-automation/actions/workflows/bdd.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/fairstack-bdd-automation/actions/workflows/bdd.yml) |
| [Launched](https://belaunched.app/) | Operating platform for parenting practices: a branded app and an AI trained on the coach's own method | [Page Object Model](https://github.com/mahirg321/launched-playwright-pom) | 51 | [![CI](https://github.com/mahirg321/launched-playwright-pom/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/launched-playwright-pom/actions/workflows/ci.yml) |

The suites are read-only against the public pages: no sign-up, no form submission, no payment.
Analytics and ad requests are blocked, so test traffic stays out of each product's numbers.
Signed-in scenarios are written and switch on when a test account is supplied. The badge is the
check that runs on every push (lint, type check and test listing). The live suite is started by
hand, so the sites are not hit on every commit.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/tests-dark.svg">
    <img src="assets/tests-light.svg" width="100%" alt="Stacked bar chart of automated tests by suite and area. Mani AI 52, Launched 51, FairStack 44.">
  </picture>
</p>

<details>
<summary>The same numbers as a table</summary>

| Suite | Navigation and content | Pricing and catalogue | Sign-in and accounts | Accessibility | SEO, legal and security | Total |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Mani AI | 22 | 6 | 8 | 4 | 12 | 52 |
| Launched | 26 | 3 | 9 | 3 | 10 | 51 |
| FairStack | 12 | 7 | 11 | 6 | 8 | 44 |

Counted with `npx playwright test --list` in each repository and grouped by spec file.

</details>

### Latest run against the live sites

| Suite | Passed | Skipped | Failed | Run on |
| --- | :---: | :---: | :---: | --- |
| Mani AI | 50 | 2 | 0 | 24 December 2026 |
| Launched | 46 | 5 | 0 | 24 December 2026 |
| FairStack | 39 | 5 | 0 | 24 December 2026 |

Skipped tests are the signed-in scenarios, which wait for a test account, and checks that are
parked on a known issue with a note saying why.

### What that run caught

All three sites had changed since the suites were written, and the suites said so on the first run:

- **Launched** added a fourth footer column and moved the sign-in link into a menu on phones.
- **Mani AI** turned the marketing checkbox on its sign-up form from an opt-out into an opt-in.
- **FairStack**: at its default positions the cost calculator showed four lines that add up to
  $37.73 under a total of $37.72. Each figure is rounded to the cent on its own. The suite now
  allows half a cent per figure and fails on anything larger.

Four tests were updated the same day. That is the job a regression suite is there to do: tell you
what moved, before a customer does.

## How a change reaches production

```mermaid
flowchart LR
    A[Approved spec<br/>and design] --> B[Risk map]
    B --> C[Acceptance checks<br/>written from the spec]
    C --> D[Automated in<br/>the framework]
    D --> E{Smoke run on<br/>the pull request}
    E -- fails --> F[Bug report<br/>with evidence]
    F --> D
    E -- passes --> G[Staging pass<br/>with evidence attached]
    G --> H([Ready to deploy])
```

The rules I hold a team to:

- Every fixed bug gets a regression test with the ticket number in its name, so it cannot come back quietly.
- A flaky test is fixed or removed within a day. A suite people have learned to ignore is worse than no suite.
- A new feature is not done until its tests exist. The acceptance checks are written from the spec, before anyone reads the developer's own testing notes.
- I test what was approved, not what was built. When the two differ, the team hears about it with evidence.
- A missing setting fails the run. It never falls back to a default that could look like a pass.

## What leading QA has meant

- **Release sign-off.** A ticket moves to "Ready to Deploy" only after it has passed on staging with evidence attached.
- **Frameworks built from zero.** Multi-module designs where one repository covers many applications, with sign-in through SSO, tokens shared between parallel workers and secrets hidden in the report logs.
- **Smoke runs inside the development pipeline.** A broken core flow is caught on the pull request and not after the merge.
- **AI evaluation.** On generative products every generation is costed and every output is reviewed by a person before the ticket passes. On reporting products every line has to be backed by the source it points to.
- **Guiding the QA team.** I build the framework and write the first test cases, then guide the team that takes it further.
- **Competitive analysis and UX feedback.** How the same job is done in competing products, written up with a suggested flow and not only as a complaint.

## Frameworks

| Repository | What it is | CI |
| --- | --- | --- |
| [multi-module-automation-framework](https://github.com/mahirg321/multi-module-automation-framework) | API, UI and performance tests in Playwright and TypeScript. Each application is a folder that the framework finds on its own, with four sign-in strategies and one sign-in per run. It ships with a demo app, so it runs without an account. | [![tests](https://github.com/mahirg321/multi-module-automation-framework/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/multi-module-automation-framework/actions/workflows/tests.yml) |
| [pytest-playwright-framework](https://github.com/mahirg321/pytest-playwright-framework) | The same design in Python with pytest and Playwright. Its README lists what changed compared to the TypeScript version, and why. | [![tests](https://github.com/mahirg321/pytest-playwright-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/mahirg321/pytest-playwright-framework/actions/workflows/tests.yml) |

## Toolbox

| Area | What I use |
| --- | --- |
| UI and end-to-end | Playwright with TypeScript and with Python. Selenium and Cypress on earlier projects |
| Test design | Page Object Model, Screenplay pattern, BDD with Gherkin, custom fixtures, tags for smoke and regression |
| API and data | Playwright's request client for automation, Postman for exploring. Supabase, PostgreSQL, MySQL and NoSQL platforms |
| Mobile | React Native apps on iOS and Android, real devices through BrowserStack, Appium for native automation |
| Load | JMeter |
| CI and reporting | GitHub Actions, HTML and Allure reports, results posted to ClickUp, Slack or Google Chat |
| AI | Output checked against the source it cites, cost tracked per generation, Claude Code for AI-assisted testing |
| Product stack I test | React, TypeScript, Vite, React Query, Supabase, LLM features on the Anthropic and OpenAI APIs |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
    <img src="assets/languages-light.svg" width="100%" alt="Bar chart of code by language across my public repositories. TypeScript 65.4%, Python 16.0%, JavaScript 15.8%, Gherkin 2.7%.">
  </picture>
</p>

## Track record

- Top Rated Plus on Upwork, 100% Job Success, 4,100+ hours.
- Head of QA for a portfolio of 15+ AI SaaS products, from AI content and video generation tools to AI research and reporting products, on web and mobile.
- QA for a HIPAA-bound healthcare platform, a cloud video surveillance platform and banking applications.

<sub>The charts on this page are drawn by <code>tools/build_assets.py</code> from <code>tools/data.json</code>. Test counts come from each suite's own test list and language shares from GitHub.</sub>
