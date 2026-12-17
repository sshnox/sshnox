<div align="center">
  <a href="https://shoaibshah.tech/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
      <img alt="Shoaib Shah — Curious by nature. Builder by choice." src="./assets/hero-dark.svg" width="100%">
    </picture>
  </a>
</div>

# Shoaib Shah

I build local-first software and developer tools, and I study data science in Lahore. I’m especially interested in what happens when a connection drops, two people edit the same document, or a file arrives in a format nobody expected.

[Portfolio](https://shoaibshah.tech/) · [LinkedIn](https://www.linkedin.com/in/sshnox/) · [Repositories](https://github.com/sshnox?tab=repositories)

## Merged contributions

- **[Archy #840](https://github.com/hslee16/Archy/pull/840) · Faster call graphs.** I collected line numbers in a list and converted them to a tuple once per edge. On a fixture with 80,000 calls to one dependency, median graph assembly time fell from **21.10 s to 0.16 s** across three runs, excluding parsing.
- **[Amplitude #2208](https://github.com/amplitude/Amplitude-TypeScript/pull/2208) · Server-side rendering.** I guarded browser tracking setup so the TypeScript SDK can initialize when the server has no document, browser history or event listeners.
- **[PETL #796](https://github.com/petl-developers/petl/pull/796) · Data integrity.** Appending rows after a partial read could overwrite existing data. I fixed the write position and added regression tests for repeated CSV and text appends.
- **[AI Knowledge Explorer #1281](https://github.com/Shubhamsaboo/awesome-llm-apps/pull/1281) and [#1282](https://github.com/Shubhamsaboo/awesome-llm-apps/pull/1282) · Reliable retries.** I kept uploads available after failed extraction and preserved the full source text when expanding graph nodes.
- **[Betaflight #5817](https://github.com/betaflight/betaflight-app/pull/5817) · Mobile controls.** I moved Blackbox Viewer actions into a compact menu on narrow screens and added regression tests for the toolbar.

<details>
<summary>More merged work in tooling, imports and documentation</summary>

- [Kubernetes minikube #24163](https://github.com/kubernetes/minikube/pull/24163) — Updated the GCP authentication example to use a public image and wait for the deployment before verification.
- [Actual Budget #9564](https://github.com/actualbudget/actual/pull/9564) — Fixed Quicken imports that failed on `U` records while keeping the amount from the `T` record.
- [PETL #823](https://github.com/petl-developers/petl/pull/823) — Added CI checks that install the wheel and source distribution in clean environments.
- [jc #902](https://github.com/kellyjonbrazil/jc/pull/902) — Preserved leading spaces in filenames parsed from `wc` output.

</details>

[All merged contributions](https://github.com/search?q=is%3Apr+author%3Asshnox+is%3Apublic+-user%3Asshnox+is%3Amerged&type=pullrequests) · [Open pull requests](https://github.com/search?q=is%3Apr+author%3Asshnox+is%3Apublic+-user%3Asshnox+is%3Aopen&type=pullrequests)

![Public repositories, stars on original projects, and merged and open pull requests in other owners’ public repositories](https://raw.githubusercontent.com/sshnox/sshnox/stats/github-stats.svg)

## Selected projects

**[mdlive](https://github.com/sshnox/Real-time-collaborative-markdown-editor) · TypeScript**  
A collaborative editing library that merges concurrent and offline edits. The RGA implementation handles operations that arrive out of order. The editor and server are still in development.

**[Transformer Lab](https://github.com/sshnox/transformer-lab) · JavaScript and CSS 3D**  
Follow a token through a transformer, pause at each stage and experiment with attention weights.

**[Signal-style chat](https://github.com/sshnox/Signal-e2e-chat) · TypeScript and libsignal**  
A local messaging prototype with two clients and a relay. It demonstrates how clients establish a session and rotate keys for each message.

**[excise](https://github.com/sshnox/excise) · Browser APIs**  
Remove EXIF, XMP and C2PA metadata from images in the browser without uploading the files.

<details>
<summary>More tools and experiments</summary>

- [gitflow](https://github.com/sshnox/CLI-git-workflow-automator) — A Go CLI for branch cleanup, interactive rebases and conventional commits.
- [ChatMeter](https://github.com/sshnox/chatmeter) — A Chromium extension that pairs a manually recorded usage snapshot with local activity estimates.
- [Company Name Cleaner](https://github.com/sshnox/company-name-cleaner) — Normalize company names in CSV files before a CRM import.
- [GitHub Stats](https://github.com/sshnox/github-stats) — Explore public repository activity and languages.
- [Landmarks 3D](https://github.com/sshnox/landmarks-3d) — Explore landmarks built procedurally in Three.js.
- [Taskbell](https://github.com/sshnox/taskbell-clock) — A standalone task clock and countdown timer.
- [Claude Usage Tracker](https://github.com/sshnox/Claude-Usage-Tracker-v2.1.0) — View session and weekly limits inside Claude.

</details>

## How I work

I use TypeScript and JavaScript for browser tools, Python for data processing, and Go and Rust for systems work. I prefer keeping data on the user’s device when possible. For bug fixes, I try to reproduce the failure in a test before changing the implementation.

[Get in touch on LinkedIn](https://www.linkedin.com/in/sshnox/) · [Visit my website](https://shoaibshah.tech/)

<details>
<summary>Behind this profile</summary>

The [stats workflow](.github/workflows/profile-stats.yml) runs hourly. The [Python renderer](scripts/profile_stats.py) counts stars on public repositories I own, excluding forks. Both pull request counts cover public repositories outside my account. The last successful snapshot stays visible if a refresh fails.

[View the contribution animation](https://raw.githubusercontent.com/sshnox/sshnox/output/snake-dark.svg) · [Animation workflow](.github/workflows/contribution-animation.yml)

</details>
