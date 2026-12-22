<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/field-notes/hero-mobile-dark.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/field-notes/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/field-notes/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/field-notes/hero-light.svg">
  <img src="assets/field-notes/hero-light.svg" alt="Shoaib Shah — local-first software and developer tools" width="100%">
</picture>

# Shoaib Shah

I build **local-first software and developer tools**, and I study data science in Lahore. I’m drawn to the awkward cases: offline edits, unreliable imports, and code that works in one environment but fails in another.

[Portfolio](https://shoaibshah.tech/) · [LinkedIn](https://www.linkedin.com/in/sshnox/) · [Repositories](https://github.com/sshnox?tab=repositories)

## Selected contributions

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="assets/field-notes/integrity-dark.svg"><img src="assets/field-notes/integrity-light.svg" width="24" height="24" alt=""></picture> Preserve existing data · PETL</h3>

Appending rows after a partial read could overwrite existing data. I fixed the write position and preserved preloaded contents, with regression tests for repeated CSV and text appends.

[Read the merged fix — #796](https://github.com/petl-developers/petl/pull/796)

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="assets/field-notes/compatibility-dark.svg"><img src="assets/field-notes/compatibility-light.svg" width="24" height="24" alt=""></picture> Handle a different environment · Amplitude</h3>

Browser tracking setup assumed that DOM and navigation APIs were available. I added environment guards and regression coverage so the TypeScript SDK’s setup handles server-side rendering.

[Read the merged fix — #2208](https://github.com/amplitude/Amplitude-TypeScript/pull/2208)

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="assets/field-notes/performance-dark.svg"><img src="assets/field-notes/performance-light.svg" width="24" height="24" alt=""></picture> Reduce repeated work · Archy</h3>

I replaced repeated tuple copying with list accumulation, then converted once per call edge. On a generated fixture with **80,000 calls to one dependency**, median graph assembly time fell from **21.10 s to 0.16 s** across three runs, excluding parsing.

[Read the merged fix and benchmark — #840](https://github.com/hslee16/Archy/pull/840)

<details>
<summary>More merged work in interfaces, imports and tooling</summary>

- [AI Knowledge Explorer #1281](https://github.com/Shubhamsaboo/awesome-llm-apps/pull/1281) and [#1282](https://github.com/Shubhamsaboo/awesome-llm-apps/pull/1282) — Kept uploads available after failed extraction and preserved full source text when expanding graph nodes.
- [Betaflight #5817](https://github.com/betaflight/betaflight-app/pull/5817) — Moved Blackbox Viewer actions into a compact menu on narrow screens and added toolbar regression tests.
- [Kubernetes minikube #24163](https://github.com/kubernetes/minikube/pull/24163) — Updated the GCP authentication example to use a public image and wait for the deployment before verification.
- [Actual Budget #9564](https://github.com/actualbudget/actual/pull/9564) — Fixed Quicken imports that failed on `U` records while keeping the amount from the `T` record.
- [PETL #823](https://github.com/petl-developers/petl/pull/823) — Added CI checks that install the wheel and source distribution in clean environments.
- [jc #902](https://github.com/kellyjonbrazil/jc/pull/902) — Preserved leading spaces in filenames parsed from `wc` output.

</details>

[All merged contributions](https://github.com/search?q=is%3Apr+author%3Asshnox+is%3Apublic+-user%3Asshnox+is%3Amerged&type=pullrequests) · [Open pull requests](https://github.com/search?q=is%3Apr+author%3Asshnox+is%3Apublic+-user%3Asshnox+is%3Aopen&type=pullrequests)

## Selected projects

### mdlive

A TypeScript library for merging concurrent and offline edits, with handling for operations that arrive out of order. I’m building it as the foundation of a collaborative Markdown editor.

**Stage:** CRDT library implemented; the editor and server remain on the roadmap.

[Explore the source](https://github.com/sshnox/Real-time-collaborative-markdown-editor) · [Design and limitations](https://github.com/sshnox/Real-time-collaborative-markdown-editor#design-notes--limitations)

### Transformer Lab

Explore six stages of a simplified Transformer pipeline, follow an animated forward pass, and adjust an illustrative attention distribution. This is an interactive teaching demo built with JavaScript and CSS 3D; it does not run a trained model.

[Open the demo](https://sshnox.github.io/transformer-lab/) · [Explore the source](https://github.com/sshnox/transformer-lab)

<a href="https://sshnox.github.io/transformer-lab/">
  <img src="assets/field-notes/transformer-lab-preview.jpg" alt="Transformer Lab: six pipeline stages, token cubes, and an attention panel with illustrative preset weights" width="620">
</a>

### excise

Inspect and remove image metadata locally in the browser. The tool runs from a single HTML file, with no build step or image upload.

[Explore the source](https://github.com/sshnox/excise) · [Run locally](https://github.com/sshnox/excise#run-locally)

<details>
<summary>More tools and experiments</summary>

- [Signal-style chat](https://github.com/sshnox/Signal-e2e-chat) — A local messaging prototype with two clients and a relay, using TypeScript and libsignal.
- [gitflow](https://github.com/sshnox/CLI-git-workflow-automator) — A Go CLI for branch cleanup, interactive rebases and conventional commits.
- [ChatMeter](https://github.com/sshnox/chatmeter) — A Chromium extension that pairs a manually recorded usage snapshot with local activity estimates.
- [Company Name Cleaner](https://github.com/sshnox/company-name-cleaner) — Normalize company names in CSV files before a CRM import.
- [GitHub Stats](https://github.com/sshnox/github-stats) — Explore public repository activity and languages.
- [Landmarks 3D](https://github.com/sshnox/landmarks-3d) — Explore landmarks built procedurally in Three.js.
- [Taskbell](https://github.com/sshnox/taskbell-clock) — A standalone task clock and countdown timer.
- [Claude Usage Tracker](https://github.com/sshnox/Claude-Usage-Tracker-v2.1.0) — View session and weekly limits inside Claude.

</details>

## How I work

I use **TypeScript and JavaScript** for browser tools, **Python** for data processing, and **Go and Rust** for systems work. I prefer keeping data on the user’s device when possible. For bug fixes, I try to reproduce the failure in a test before changing the implementation.

If you’re working on collaborative software, developer tools, or a stubborn bug, [get in touch on LinkedIn](https://www.linkedin.com/in/sshnox/).

<details>
<summary>Activity and the details behind this profile</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sshnox/sshnox/stats/github-stats.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/sshnox/sshnox/stats/github-stats-light.svg">
  <img src="https://raw.githubusercontent.com/sshnox/sshnox/stats/github-stats.svg" alt="Public repositories, stars on original projects, and merged and open pull requests in other owners’ public repositories" width="420">
</picture>

The [stats workflow](.github/workflows/profile-stats.yml) runs hourly. The [Python renderer](scripts/profile_stats.py) counts stars on public repositories I own, excluding forks. Both pull request counts cover public repositories outside my account. The last successful snapshot stays visible if a refresh fails.

[View the contribution animation](https://raw.githubusercontent.com/sshnox/sshnox/output/snake-dark.svg) · [Animation workflow](.github/workflows/contribution-animation.yml)

</details>

