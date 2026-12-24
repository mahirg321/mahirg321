<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Mahir Galoriya, Lead QA Engineer. I break systems before production does. Developer turned system breaker: root cause analysis, reverse engineering, security and performance testing, automation and CI release gates.">
</p>

<h3 align="center">I don't test features. I take systems apart.</h3>

I wrote production code before I started breaking it. So I don't stop at "it fails". I open the
code, follow the request through every layer, find the exact line, query or setting that caused it,
and leave a gate behind so it cannot ship twice.

Lead QA Engineer, 8+ years in quality engineering. Head of QA for a portfolio of 15+ AI SaaS
products, and QA for platforms in healthcare, video surveillance and banking.

<p align="center">
  <img src="assets/scoreboard.svg" width="100%" alt="147 automated tests aimed at three live products. 135 passed on the last live run, 24 December 2026. 0 failed, 12 skipped, and each one says why. 3 of 3 live sites where the first run caught a real change.">
</p>

## 01 // The whole system, gate by gate

Most testing starts at the screen. Mine starts at the commit and does not stop until production.
This is the line of gates I put around a product. Every gate has its own tools and its own job, and
not one of them is there for decoration.

<p align="center">
  <img src="assets/pipeline.svg" width="100%" alt="Nine gates from commit to production: recon, code check, API, data, web, mobile, load, security and ship gate. The tools for each gate are in the table below.">
</p>

| Gate | What I am hunting | Tools |
| --- | --- | --- |
| **01 Recon** | How the system really works: every request, every dependency, every assumption nobody wrote down | Chrome DevTools, Postman, Playwright Trace Viewer, HAR captures |
| **02 Code check** | Bugs, code smells, duplicated logic and risky changes, before a person spends review time on them | SonarQube, ESLint, TypeScript in strict mode |
| **03 API** | Wrong status codes, broken contracts, calls that work without a token, writes that return 200 and save the wrong thing | Playwright's request client, Postman, pytest, response schema checks |
| **04 Data** | Duplicates after a retry, orphan rows after a delete, an audit trail that does not match what happened | PostgreSQL, Supabase, MySQL, plain SQL |
| **05 Web** | Broken user flows and accessibility failures, on real pages in real browsers | Playwright, Selenium, Cypress, axe-core |
| **06 Mobile** | Refused permissions, uploads cut halfway, work done offline and synced late | Appium, BrowserStack real devices, iOS and Android |
| **07 Load** | The point where it slows down, and the point where it falls over | k6, JMeter, Grafana, p95 budgets in the suite |
| **08 Security** | Access that should have been refused, and data that should never have left | Burp Suite, OWASP ZAP, the OWASP Top 10 as the checklist |
| **09 Ship gate** | A build that is not ready, however green it looks | GitHub Actions, Docker, Allure, Slack |

## 02 // Reverse engineer first. Root cause always.

Hand me a system with no documentation. I map it from the outside in: the requests the client
makes, the order they go in, what each one returns and where the tokens come from. By the time I
write the first test I know how it is built. That is why my tests break a system where it is weak,
and not where it is easy to click.

A report that says "it is broken" is a symptom with a ticket number. I keep going down until I can
name the layer, the cause and the fix. Then I leave a test behind that fails if it ever comes back.

<p align="center">
  <img src="assets/rca.svg" width="100%" alt="Root cause analysis in five steps: symptom, reproduce, isolate, root cause, guard. Most bug reports stop at step 1. Mine end at step 5.">
</p>

These are real. The first five were all passing when I found them, which is exactly why nobody had
reported them.

| What everyone saw | What was actually wrong | The guard I left behind |
| --- | --- | --- |
| Every CI run was green | `continue-on-error: true` in the workflow and `\|\| true` in the runner script. The pipeline could not fail | The run exits non-zero when any application fails |
| Two applications tested in one run, both passing | The settings loader wrote each app's file into the shared process environment, so the second app ran against the first app's base URL | Each application's settings are read into their own object |
| A run with a forgotten setting still passed | A missing base URL fell back to localhost and a dummy token, so it tested the wrong host without a word | A missing setting stops the run at once and names the file |
| Create and update tests all passed | They checked for a 200 and stopped. A 200 with the wrong data saved would have passed | Every write is read back and compared |
| Update and merge tests all passed | They edited the first item in the list, which belonged to a real user, and merged the two newest contacts in the system | Every test creates the records it changes |
| A cost calculator that looked fine | Four lines added up to $37.73 under a total of $37.72, because each figure is rounded to the cent on its own | The suite allows half a cent per figure and fails on anything larger |

The first five are written up, with the fix beside each one, in
[pytest-playwright-framework](https://github.com/mahirg321/pytest-playwright-framework#what-changed-compared-to-the-ts-version).
The last one is from a live product, and the check lives in
[fairstack-bdd-automation](https://github.com/mahirg321/fairstack-bdd-automation).

## 03 // Security: I attack it first

A hidden button is not a permission. I test where an attacker works: straight at the API, in the
traffic between the client and the server, and in what the system gives away when it fails.

| Target | How I go after it |
| --- | --- |
| **Broken access control** | Swap record ids between tenants and between roles, at the API and never only in the UI |
| **Sessions and tokens** | A token that expires in the middle of a flow. A removed user who is still signed in. A retry that must not create a second record |
| **Row-level security** | Count the rows each user gets back. A blocked read returns zero rows and no error, so a test that waits for an error proves nothing |
| **The ways around it** | Views, service-role functions, storage policies and realtime channels each get their own tests |
| **Data that leaks** | Tokens and personal data in logs, reports and error bodies. Errors that describe the internals |
| **Tampered requests** | Intercept the request, change what the screen would never send, and replay it |

**Tools:** Burp Suite for intercepting and replaying, OWASP ZAP for scanning, Postman and
Playwright's request client for the access matrix. My own
[framework](https://github.com/mahirg321/multi-module-automation-framework) hides tokens, passwords
and cookies in its report logs, because a test report is an attack surface too.

Anything that looks like a vulnerability goes to the lead developer privately, with steps and
evidence. It never goes into a shared ticket.

## 04 // Performance: p95 or it's a guess

"It feels fast" is not a measurement. I put a number on it and make the build fail when the number
is missed.

- **Load it.** k6 and JMeter for ramp, spike and soak runs.
- **Watch it.** Grafana for p95, error rate and throughput while the load is running. One check on its own can look fine while the trend is falling apart.
- **Gate it.** The p95 limit lives inside the test suite, so a slow build fails exactly like a broken one.
- **Prove it.** My public framework ships a load test you can run today: [100 uploads, 10 at a time](https://github.com/mahirg321/multi-module-automation-framework/blob/main/modules/documents/performance/upload.spec.ts), zero failures allowed and a p95 limit on top.

## 05 // Live fire: three production products

Looking good against a demo app is easy. These suites are aimed at three live AI SaaS products, and
each one is written in a different design so the three styles can be read side by side.

| Product | What it does | Suite | Tests | Checks on every push |
| --- | --- | --- | :---: | --- |
| [Mani AI](https://maniai.com/) | Turns a brand's website into UGC-style videos and ads, ready to schedule and publish | [Screenplay pattern](https://github.com/mahirg321/maniai-screenplay-e2e) | 52 | [![e2e](https://github.com/mahirg321/maniai-screenplay-e2e/actions/workflows/e2e.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/maniai-screenplay-e2e/actions/workflows/e2e.yml) |
| [FairStack](https://fairstack.ai/) | One studio for AI images, video, voice and music, priced per generation with the cost shown first | [BDD with Gherkin](https://github.com/mahirg321/fairstack-bdd-automation) | 44 | [![BDD](https://github.com/mahirg321/fairstack-bdd-automation/actions/workflows/bdd.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/fairstack-bdd-automation/actions/workflows/bdd.yml) |
| [Launched](https://belaunched.app/) | Operating platform for parenting practices: a branded app and an AI trained on the coach's own method | [Page Object Model](https://github.com/mahirg321/launched-playwright-pom) | 51 | [![CI](https://github.com/mahirg321/launched-playwright-pom/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/launched-playwright-pom/actions/workflows/ci.yml) |

<p align="center">
  <img src="assets/tests.svg" width="100%" alt="Stacked bar chart of automated tests by suite and area. Mani AI 52, Launched 51, FairStack 44. The numbers are in the table below.">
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

### The last run against the live sites

| Suite | Passed | Skipped | Failed | Run on |
| --- | :---: | :---: | :---: | --- |
| Mani AI | 50 | 2 | 0 | 24 December 2026 |
| Launched | 46 | 5 | 0 | 24 December 2026 |
| FairStack | 39 | 5 | 0 | 24 December 2026 |

Skipped tests are the signed-in scenarios, which wait for a test account, and checks that are
parked on a known issue with a note saying why.

### What it caught on day one

All three sites had changed since the suites were written, and the suites said so on the first run:

- **Launched** added a fourth footer column and moved the sign-in link into a menu on phones.
- **Mani AI** turned the marketing checkbox on its sign-up form from an opt-out into an opt-in.
- **FairStack** showed a calculator total one cent away from the sum of its own lines.

Four tests were updated the same day. That is the whole point of a regression suite: it tells you
what moved before a customer does.

The suites are read-only against the public pages: no sign-up, no form submission, no payment.
Analytics and ad requests are blocked, so test traffic stays out of each product's numbers. The
badge is the check that runs on every push (lint, type check and test listing). The live suite is
started by hand, so the sites are not hit on every commit.

## 06 // Frameworks you can clone and run

| Repository | What it is | CI |
| --- | --- | --- |
| [multi-module-automation-framework](https://github.com/mahirg321/multi-module-automation-framework) | API, UI and performance tests in Playwright and TypeScript. Each application is a folder that the framework finds on its own, with four sign-in strategies and one sign-in per run. It ships with a demo app, so it runs without an account. | [![tests](https://github.com/mahirg321/multi-module-automation-framework/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/multi-module-automation-framework/actions/workflows/tests.yml) |
| [pytest-playwright-framework](https://github.com/mahirg321/pytest-playwright-framework) | The same design in Python with pytest and Playwright. Its framework tests were mutation-checked: every core function was broken on purpose to prove a test fails. | [![tests](https://github.com/mahirg321/pytest-playwright-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/mahirg321/pytest-playwright-framework/actions/workflows/tests.yml) |

**And one that stays private: a runner that repairs itself.** It reads the ticket, pulls out the
acceptance criteria, runs the tests mapped to each one and decides the verdict from fixed rules.
When a developer renames a key, a test id or a label, it finds the new name, updates its own script
and raises the change for review. The guardrails matter more than the repair:

- It may fix how a test finds something. It may never change what the test checks.
- It cannot delete a test, skip a test or loosen an assertion.
- An element that is gone, and not renamed, is reported as a possible product bug.
- The AI never decides a pass. Verdicts come from assertions and rules.

## 07 // Arsenal

| Layer | What I reach for |
| --- | --- |
| Recon and reverse engineering | Chrome DevTools, Playwright Trace Viewer, HAR captures, Postman |
| Static analysis | SonarQube, ESLint, TypeScript in strict mode |
| UI and end-to-end | Playwright with TypeScript and with Python. Selenium and Cypress on earlier projects |
| Test design | Page Object Model, Screenplay pattern, BDD with Gherkin, custom fixtures, tags for smoke and regression |
| API | Playwright's request client for automation, Postman for exploring, pytest |
| Data | PostgreSQL, Supabase, MySQL and NoSQL platforms |
| Mobile | React Native apps on iOS and Android, real devices through BrowserStack, Appium for native automation |
| Performance | k6, JMeter, Grafana |
| Security | Burp Suite, OWASP ZAP |
| Accessibility | axe-core inside the Playwright suites |
| CI and reporting | GitHub Actions, Docker, HTML and Allure reports, results posted to ClickUp, Slack or Google Chat |
| AI | Output checked against the source it cites, cost tracked per generation, Claude Code for AI-assisted testing |
| Product stack I test | React, TypeScript, Vite, React Query, Supabase, LLM features on the Anthropic and OpenAI APIs |

<p align="center">
  <img src="assets/languages.svg" width="100%" alt="Bar chart of code by language across my public repositories. TypeScript 63.5%, Python 18.5%, JavaScript 15.3%, Gherkin 2.6%.">
</p>

## 08 // The rules I hold a team to

- Every fixed bug gets a regression test with the ticket number in its name, so it cannot come back quietly.
- A flaky test is fixed or removed within a day. A suite people have learned to ignore is worse than no suite.
- A new feature is not done until its tests exist. The acceptance checks are written from the spec, before anyone reads the developer's own testing notes.
- I test what was approved, not what was built. When the two differ, the team hears about it with evidence.
- A missing setting fails the run. It never falls back to a default that could look like a pass.

## Track record

- Head of QA for a portfolio of 15+ AI SaaS products, from AI content and video generation tools to AI research and reporting products, on web and mobile.
- QA for a HIPAA-bound healthcare platform, a cloud video surveillance platform and banking applications.
- Release sign-off: a ticket moves to "Ready to Deploy" only after it has passed on staging with evidence attached.
- Top Rated Plus on Upwork, 100% Job Success, 4,100+ hours.

<h3 align="center">If it can break, I will find out how. Before your users do.</h3>

<sub>The graphics on this page are drawn by <code>tools/build_assets.py</code> from <code>tools/data.json</code>. Test counts come from each suite's own test list and language shares from GitHub.</sub>
