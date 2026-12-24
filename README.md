<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Mahir Galoriya, Senior QA Engineer and QA lead. I break systems before production does. Developer turned system breaker: root cause analysis, reverse engineering, security and performance testing, automation and CI release gates.">
</p>

<h3 align="center">I don't test features. I take systems apart.</h3>

<p align="center">
  <img src="assets/credentials.svg" width="100%" alt="Upwork: Top Rated Plus badge, 100% Job Success, 4,100+ hours worked. 9+ years in QA. 15+ AI SaaS products.">
</p>

<p align="center">
  <img src="assets/stats.svg" width="100%" alt="2,937+ automated tests, 4,396+ commits and 1,149+ pull requests. Career totals across client work, most of it in private repositories.">
</p>

<p align="center">
  <img src="assets/leadership.svg" width="100%" alt="90 engineers, one standard. I set up the QA function from scratch: the strategy, the process and the team. Led a team of 90 QA engineers. QA teams from scratch, standard processes, standard methodologies, competitive analysis. Domains: AI SaaS, blockchain, IoT, VSaaS, networking, fintech, healthcare, SDKs.">
</p>

<p align="center">
  <img src="assets/arsenal.svg" width="100%" alt="Tools. Languages and automation: TypeScript, JavaScript, Python, Playwright, Selenium, Cypress, pytest, Cucumber. API, data and mobile: Postman, PostgreSQL, Supabase, MySQL, Appium, BrowserStack, Android, iOS. Load, security and code quality: k6, JMeter, Grafana, Burp Suite, OWASP ZAP, SonarQube, ESLint, Chrome DevTools. CI, AI and the stack I test: GitHub Actions, Docker, Git, Slack, ClickUp, Claude, React, Vite.">
</p>

<p align="center">
  <img src="assets/pipeline.svg" width="100%" alt="Nine gates from commit to production, each with its tools. Recon: Chrome DevTools, Postman, Playwright Trace, HAR captures. Code check: SonarQube, ESLint, TypeScript strict. API: Playwright API, Postman, pytest, schema checks. Data: PostgreSQL, Supabase, MySQL, SQL. Web: Playwright, Selenium, Cypress, axe-core. Mobile: Appium, BrowserStack, iOS and Android. Load: k6, JMeter, Grafana, p95 budgets. Security: Burp Suite, OWASP ZAP, OWASP Top 10. Ship gate: GitHub Actions, Docker, Allure, Slack.">
</p>

<p align="center">
  <img src="assets/rca.svg" width="100%" alt="Root cause analysis in five steps: symptom, reproduce, isolate, root cause, guard. Most bug reports stop at step 1. Mine end at step 5.">
</p>

<details>
<summary><b>Six real cases, from symptom to guard</b></summary>
<br>

| Symptom | Root cause | Guard |
| --- | --- | --- |
| CI was always green | `continue-on-error: true` and `\|\| true`. The pipeline could not fail | Non-zero exit when an app fails |
| Two apps in one run, both passing | Shared process environment: app two ran on app one's base URL | Settings held per app |
| A forgotten setting still passed | It fell back to localhost and a dummy token | A missing setting stops the run |
| Every write test passed | They checked for a 200 and stopped | Every write is read back |
| Every update test passed | They edited a real user's record | Tests create their own data |
| A calculator that looked fine | $37.73 of lines under a $37.72 total | Half a cent per figure, no more |

Rows one to five: [pytest-playwright-framework](https://github.com/mahirg321/pytest-playwright-framework#what-changed-compared-to-the-ts-version). Row six: [fairstack-bdd-automation](https://github.com/mahirg321/fairstack-bdd-automation).

</details>

<p align="center">
  <img src="assets/security.svg" width="100%" alt="Security, I attack it first. Targets: broken access (swap ids across tenants and roles), sessions (expired and revoked tokens), row-level security (count the rows each user gets), ways around it (views, functions, storage, realtime), data leaks (logs, reports and error bodies), tampering (intercept, change, replay). Tools: Burp Suite, OWASP ZAP, Postman, Playwright API.">
</p>

<p align="center">
  <img src="assets/load.svg" width="100%" alt="Performance: p95 or it's a guess. The load test in my public framework runs 100 uploads, 10 at the same time, with 0 failures allowed and a p95 limit of under 2,000 ms by default. The build fails when the limit is missed. Tools: k6, JMeter, Grafana, p95 budgets in the suite.">
</p>

## Open the code

| Target | Repository | Tests | CI |
| --- | --- | :---: | --- |
| [Mani AI](https://maniai.com/) | [Screenplay pattern](https://github.com/mahirg321/maniai-screenplay-e2e) | 52 | [![e2e](https://github.com/mahirg321/maniai-screenplay-e2e/actions/workflows/e2e.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/maniai-screenplay-e2e/actions/workflows/e2e.yml) |
| [FairStack](https://fairstack.ai/) | [BDD with Gherkin](https://github.com/mahirg321/fairstack-bdd-automation) | 44 | [![BDD](https://github.com/mahirg321/fairstack-bdd-automation/actions/workflows/bdd.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/fairstack-bdd-automation/actions/workflows/bdd.yml) |
| [Launched](https://belaunched.app/) | [Page Object Model](https://github.com/mahirg321/launched-playwright-pom) | 51 | [![CI](https://github.com/mahirg321/launched-playwright-pom/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/launched-playwright-pom/actions/workflows/ci.yml) |
| Framework | [Multi-module, TypeScript](https://github.com/mahirg321/multi-module-automation-framework) | | [![tests](https://github.com/mahirg321/multi-module-automation-framework/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/mahirg321/multi-module-automation-framework/actions/workflows/tests.yml) |
| Framework | [pytest and Playwright, Python](https://github.com/mahirg321/pytest-playwright-framework) | | [![tests](https://github.com/mahirg321/pytest-playwright-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/mahirg321/pytest-playwright-framework/actions/workflows/tests.yml) |

<p align="center">
  <img src="assets/tests.svg" width="100%" alt="Stacked bar chart of the automated tests in three public suites by area. Mani AI 52, Launched 51, FairStack 44, 147 in total. Last live run on 24 December 2026: 135 passed, 12 skipped, 0 failed. The numbers are in the table below.">
</p>

<details>
<summary>The chart as a table</summary>
<br>

| Suite | Navigation and content | Pricing and catalogue | Sign-in and accounts | Accessibility | SEO, legal and security | Total |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Mani AI | 22 | 6 | 8 | 4 | 12 | 52 |
| Launched | 26 | 3 | 9 | 3 | 10 | 51 |
| FairStack | 12 | 7 | 11 | 6 | 8 | 44 |

</details>

<h3 align="center">If it can break, I will find out how. Before your users do.</h3>

<p align="center"><sub>Brand icons from Simple Icons. Logos belong to their owners.</sub></p>
