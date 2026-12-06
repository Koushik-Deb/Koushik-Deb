<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/card-dark.svg">
  <img src="./assets/card-light.svg" width="100%" alt="Koushik Deb, Senior Backend Engineer working in Node.js, Java and Python. Senior Software Engineer II at House of Math via Cefalo, feature lead for the US K-12 expansion and owner of Stripe and Vipps billing. A scanning beam passes over a subscription renewal log where a duplicate webhook is dropped. Results: 15% fewer recurring-payment failures, 750+ to 3,300+ paying subscribers, about 45% lift in free-to-paid conversion, about 100 times faster sanctions screening.">
</picture>

<p align="center">
  <a href="https://koushik-deb.vercel.app"><img src="https://img.shields.io/badge/Portfolio-0B6670?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"></a> <a href="https://koushik-deb.vercel.app/cv/Koushik-Deb-CV.pdf"><img src="https://img.shields.io/badge/CV-0B3A40?style=for-the-badge" alt="CV"></a> <a href="https://linkedin.com/in/koushik-deb"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a> <a href="https://leetcode.com/u/Koushik_Deb/"><img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=111827" alt="LeetCode"></a> <a href="mailto:koushik.imon@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

I build the backend systems products run on, from **payments and sign-in to real-time data and AI**. Five years across edtech, fintech and real-time systems; today I own subscription billing at House of Math, a Norwegian edtech platform, and I am feature lead for its US K-12 expansion. Open to senior backend roles.

## How I work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/workflow-dark.svg">
  <img src="./assets/workflow-light.svg" width="100%" alt="How I work, as an agent pipeline with my GO at four stages: 1 Understand, sources kept verbatim and open questions listed. 2 Impact: what else could break, a guard test for each risk. 3 Plan with a test for each case, challenged by two agents. 4 Build tests first, with at least 95% of changed lines covered. 5 Fresh review by an agent that sees only the ask and the diff. 6 Browser checks and a pull request; I run anything on production. Guard hooks keep agents away from production.">
</picture>

I build features with agent pipelines I made in Claude Code and use them on real work. An autopilot carries a feature from the request to a tested, reviewed pull request and stops for my GO on the requirements, the impact and the plan. Merges and production stay with me.

| Piece | How it works |
|---|---|
| **Context-blind reviewer** | Gets only the ask and the diff, never my reasoning, so it judges the code rather than my explanation of it. Every finding needs a file:line and a real case where it breaks; "nothing found" is a valid answer. |
| **Adversarial plan challenger** | One agent attacks a plan: wrong facts, a simpler way, missing cases, risky order. A second, fresh agent tries to prove each point wrong. Only points that survive, and that I re-check at the cited line, are reported. |
| **Regression hunter** | Before the plan, it maps everything outside the feature that a change could break (callers, API contracts, schema, billing gates, permissions) and which of those already have a test. Each risk gets a guard test. |
| **UI critic** | Judges screens from screenshots alone, in light and dark, at several widths and in every state, without seeing the designer's reasoning. |
| **Coverage gate** | The target is 100% of the lines a feature changes, with the gate at 95%. Every uncovered line is tested or listed with its reason. |
| **Guard hooks** | Every command and tool call is checked before it runs: no production, no SSH, no live payment keys, no merges or protected-branch pushes, and no agent tool that sends a message or writes to payments. |
| **One rulebook** | Only real problems, the smallest change, reuse first, readable names, few comments. The agents are held to the same bar as I am. |

## What I bring to a backend team

<table>
  <tr>
    <td width="50%" valign="top">
      <sub><code>01</code></sub> <b>APIs and services</b><br>
      <sub>Services that stay correct under retries and reordering.</sub><br><br>
        <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
        <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js">
        <img src="https://img.shields.io/badge/Java-E76F00?style=flat-square&logo=openjdk&logoColor=white" alt="Java">
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
        <img src="https://img.shields.io/badge/Express-000000?style=flat-square&logo=express&logoColor=white" alt="Express">
        <img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot">
        <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
        <img src="https://img.shields.io/badge/GraphQL-E10098?style=flat-square&logo=graphql&logoColor=white" alt="GraphQL">
        <img src="https://img.shields.io/badge/REST-0B3A40?style=flat-square&logo=openapiinitiative&logoColor=5CC4CB" alt="REST">
        <img src="https://img.shields.io/badge/Event--driven-0B3A40?style=flat-square" alt="Event-driven">
    </td>
    <td width="50%" valign="top">
      <sub><code>02</code></sub> <b>Payments and billing</b><br>
      <sub>Subscriptions that charge exactly once, on two providers.</sub><br><br>
        <img src="https://img.shields.io/badge/Stripe-635BFF?style=flat-square&logo=stripe&logoColor=white" alt="Stripe">
        <img src="https://img.shields.io/badge/Vipps_Recurring-FF5B24?style=flat-square" alt="Vipps Recurring">
        <img src="https://img.shields.io/badge/Vipps_ePayment-FF5B24?style=flat-square" alt="Vipps ePayment">
        <img src="https://img.shields.io/badge/Idempotent_webhooks-0B3A40?style=flat-square" alt="Idempotent webhooks">
        <img src="https://img.shields.io/badge/Proration-0B3A40?style=flat-square" alt="Proration">
        <img src="https://img.shields.io/badge/Freemium_trials-0B3A40?style=flat-square" alt="Freemium trials">
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <sub><code>03</code></sub> <b>Identity and access</b><br>
      <sub>Sign-in and roles that never grant too much.</sub><br><br>
        <img src="https://img.shields.io/badge/SAML_2.0-0B3A40?style=flat-square" alt="SAML 2.0">
        <img src="https://img.shields.io/badge/Okta-007DC1?style=flat-square&logo=okta&logoColor=white" alt="Okta">
        <img src="https://img.shields.io/badge/Clever-1464FF?style=flat-square" alt="Clever">
        <img src="https://img.shields.io/badge/OAuth-EB5424?style=flat-square&logo=auth0&logoColor=white" alt="OAuth">
        <img src="https://img.shields.io/badge/Microsoft_SSO-0078D4?style=flat-square" alt="Microsoft SSO">
        <img src="https://img.shields.io/badge/Roster_sync-0B3A40?style=flat-square" alt="Roster sync">
        <img src="https://img.shields.io/badge/Page--level_RBAC-0B3A40?style=flat-square" alt="Page-level RBAC">
    </td>
    <td width="50%" valign="top">
      <sub><code>04</code></sub> <b>Data and streaming</b><br>
      <sub>Events and data at 70M-customer scale.</sub><br><br>
        <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
        <img src="https://img.shields.io/badge/TimescaleDB-FDB515?style=flat-square&logo=timescale&logoColor=111827" alt="TimescaleDB">
        <img src="https://img.shields.io/badge/Apache_Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white" alt="Apache Kafka">
        <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis">
        <img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white" alt="MongoDB">
        <img src="https://img.shields.io/badge/Oracle-F80000?style=flat-square" alt="Oracle">
        <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL">
        <img src="https://img.shields.io/badge/Apache_Lucene-4B4B4B?style=flat-square&logo=apachelucene&logoColor=white" alt="Apache Lucene">
        <img src="https://img.shields.io/badge/Knex_%C2%B7_Objection-0B3A40?style=flat-square" alt="Knex · Objection">
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <sub><code>05</code></sub> <b>Cloud and infrastructure</b><br>
      <sub>Production and staging defined as code.</sub><br><br>
        <img src="https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=googlecloud&logoColor=white" alt="Google Cloud">
        <img src="https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white" alt="Terraform">
        <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
        <img src="https://img.shields.io/badge/Cloud_Run-4285F4?style=flat-square&logo=googlecloud&logoColor=white" alt="Cloud Run">
        <img src="https://img.shields.io/badge/Pub%2FSub-4285F4?style=flat-square&logo=googlecloud&logoColor=white" alt="Pub/Sub">
        <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes">
        <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square" alt="AWS">
        <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">
        <img src="https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white" alt="Jenkins">
        <img src="https://img.shields.io/badge/Vault-FFEC6E?style=flat-square&logo=vault&logoColor=111827" alt="Vault">
    </td>
    <td width="50%" valign="top">
      <sub><code>06</code></sub> <b>AI and retrieval</b><br>
      <sub>Retrieval that is measured, not guessed.</sub><br><br>
        <img src="https://img.shields.io/badge/RAG-0B6670?style=flat-square" alt="RAG">
        <img src="https://img.shields.io/badge/LLM_APIs-0B6670?style=flat-square" alt="LLM APIs">
        <img src="https://img.shields.io/badge/Embeddings-0B6670?style=flat-square" alt="Embeddings">
        <img src="https://img.shields.io/badge/BM25_%2B_vector-0B6670?style=flat-square" alt="BM25 + vector">
        <img src="https://img.shields.io/badge/Reranking-0B6670?style=flat-square" alt="Reranking">
        <img src="https://img.shields.io/badge/RAGAS-0B6670?style=flat-square" alt="RAGAS">
        <img src="https://img.shields.io/badge/Tool_calling-0B6670?style=flat-square" alt="Tool calling">
        <img src="https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white" alt="Claude Code">
        <img src="https://img.shields.io/badge/Subagents-0B6670?style=flat-square" alt="Subagents">
        <img src="https://img.shields.io/badge/Hooks-0B6670?style=flat-square" alt="Hooks">
        <img src="https://img.shields.io/badge/MCP-111827?style=flat-square&logo=modelcontextprotocol&logoColor=white" alt="MCP">
    </td>
  </tr>
</table>

## Selected work

<sub>Systems where correctness costs money. Each links to a design doc: the problem, why it was hard, how it was solved and what I would do next.</sub>

| Area | What I built | Result |
|---|---|---|
| **01 · Payments and SaaS**<br><sub>Revenue keeps arriving, whichever way customers pay.</sub> | Stripe runs every subscription while Vipps Recurring collects from Vipps payers; an idempotent webhook marks each invoice paid exactly once. Owner of the platform, Family Account and the card-free Freemium trial.<br><sub>[Billing design doc](https://koushik-deb.vercel.app/case-studies/payments/vipps-stripe-recurring-billing) · [Family Account](https://koushik-deb.vercel.app/case-studies/payments/family-account-proration) · [Vipps merchant migration](https://koushik-deb.vercel.app/case-studies/payments/vipps-mobilepay-migration)</sub> | **−15%** failed renewals<br>**750+ → 3,300+** subscribers<br>**~45%** free-to-paid |
| **02 · B2B platform**<br><sub>Districts sign in with what they already use, and see only what they should.</sub> | Feature lead for the US K-12 expansion: Okta SAML 2.0 and Clever SSO where the roster decides school and role, roster sync, a region-scoped admin panel and teacher insights.<br><sub>[Okta SSO design doc](https://koushik-deb.vercel.app/case-studies/identity/okta-sso-rostering) · [Clever and roster sync](https://koushik-deb.vercel.app/case-studies/identity/clever-sso-roster-sync)</sub> | **Seamless sign-in:** students and teachers keep the Okta or Clever login their district already uses |
| **03 · Data at scale**<br><sub>Checks and rewards for 70M customers, as each transaction happens.</sub> | Namescreen: bigram matching with Dice scoring over an in-memory Lucene index, with lists hot-swapped by a blue-green engine. Also part of the team behind a Kafka Streams campaign engine that pays each reward once.<br><sub>[Namescreen design doc](https://koushik-deb.vercel.app/case-studies/search/namescreen-engine) · [Real-time campaigns](https://koushik-deb.vercel.app/case-studies/data/campaign-management-realtime)</sub> | **~100×** faster screening<br>**70M+** customers |
| **04 · Real-time systems**<br><sub>Video calls stay smooth as more people join.</sub> | Video calling with chat on the Janus WebRTC SFU: dominant-speaker detection, selective-subscription pagination, and authenticated joins before any stream flows. | Bandwidth that does not grow with the size of the call |
| **05 · Applied AI**<br><sub>Answers from the business's own documents, checked before they go out.</sub> | Agent Engine *(co-built, in progress)*: multi-tenant support agents with hybrid BM25 + vector retrieval, reranking, per-tenant tool calling and grounding checks.<br><sub>[Agent Engine design doc](https://koushik-deb.vercel.app/case-studies/ai/agent-engine)</sub> | Retrieval measured with **RAGAS** |

## Experience

**Senior Software Engineer II** · House of Math (Norway), via Cefalo · <sub>Feb 2025 – present</sub>
- Feature lead for the US K-12 B2B expansion: Okta SAML 2.0 and Clever SSO with roster sync, a region-scoped admin panel for district and school administrators, and teacher insights driven by a configurable rule engine.
- Own subscription billing on Stripe and Vipps, including Family Account with prorated mid-cycle licence changes and a card-free Freemium trial. The platform has supported growth from 750+ to 3,300+ paying subscribers.
- Provisioned production and staging on GCP with Terraform, and extended the TimescaleDB student-telemetry pipeline.

**Software Engineer** · TigerIT Ltd. · <sub>Aug 2022 – Feb 2025</sub>
- Built a real-time video calling platform with chat on the Janus WebRTC SFU, with dominant-speaker detection and selective-subscription pagination for large sessions.
- Implemented authentication and authorisation across the platform to prevent unauthorised session access.

**Engineer** · bKash Ltd. · <sub>Aug 2021 – Jul 2022</sub>
- Designed the Namescreen sanctions-screening engine and built the data-serving layer over the data warehouse (GraphQL and REST).
- Contributed to a near-real-time campaign management system, and migrated internal authentication from LDAP to Microsoft SSO.

**Career break** · <sub>Jul 2020 – Jul 2021</sub> · Returned to full-time engineering in August 2021 after the COVID-19 pandemic.

**Associate Software Engineer** · Orbitax · <sub>Jan 2020 – Jun 2020</sub> · Cross-platform iOS and Android features in React Native.

<sub>BSc in Computer Science, University of Dhaka (CGPA 3.82 / 4.00) · English (full professional), Bengali (native) · Most of my professional work lives in private client repositories.</sub>

## Problem solving

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/leetcode-dark.svg">
  <img src="./assets/leetcode-light.svg" width="100%" alt="LeetCode statistics for Koushik_Deb: problems solved, contest rating and global contest ranking. Refreshed daily.">
</picture>

<sub>Refreshed daily from [leetcode.com/u/Koushik_Deb](https://leetcode.com/u/Koushik_Deb/) by a GitHub Action in this repo.</sub>
