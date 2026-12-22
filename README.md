<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/workshop/hero-mobile-static-dark.svg">
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/workshop/hero-mobile-static-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/workshop/hero-static-dark.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/workshop/hero-static-light.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/hero-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/hero-dark.svg">
  <img src="assets/workshop/hero-light.svg" alt="Shoaib Shah — SSHNOX Software Workshop. Local-first software and developer tools, from Lahore, Pakistan." width="100%">
</picture>

I’m **Shoaib**, a data science student in Lahore building **local-first software and developer tools**. I care about the details that make software hold up: keeping data intact, handling different runtimes, and avoiding unnecessary work.

My open-source work includes fixes in **PETL**, **Amplitude’s TypeScript SDK**, and **Archy**. Here are a few of those fixes, the tools I’m building, and the experiments on my workbench.

<p>
  <a href="https://sshnox.github.io/transformer-lab/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/workshop/link-demo-dark.svg"><img src="assets/workshop/link-demo-light.svg" alt="Open Transformer Lab" width="180" height="47"></picture></a>
  <a href="https://github.com/sshnox?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/workshop/link-repos-dark.svg"><img src="assets/workshop/link-repos-light.svg" alt="Explore my repositories" width="180" height="47"></picture></a>
  <a href="https://www.linkedin.com/in/sshnox/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/workshop/link-contact-dark.svg"><img src="assets/workshop/link-contact-light.svg" alt="Connect with Shoaib" width="180" height="47"></picture></a>
</p>

<h2><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/section-contributions-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/section-contributions-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/section-contributions-dark.svg">
  <img src="assets/workshop/section-contributions-light.svg" alt="Selected contributions" width="100%">
</picture></h2>

<a href="https://github.com/petl-developers/petl/pull/796"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/proof-petl-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/proof-petl-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/proof-petl-dark.svg">
  <img src="assets/workshop/proof-petl-light.svg" alt="PETL — Preserve every row. Merged PR 796. Existing data stays intact when appending." width="100%">
</picture></a>

Appending after a partial read could overwrite existing rows. I fixed the write position and preserved preloaded contents, with regression tests for repeated CSV and text appends. **[Read the merged fix →](https://github.com/petl-developers/petl/pull/796)**

<a href="https://github.com/amplitude/Amplitude-TypeScript/pull/2208"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/proof-amplitude-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/proof-amplitude-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/proof-amplitude-dark.svg">
  <img src="assets/workshop/proof-amplitude-light.svg" alt="Amplitude TypeScript — Respect the runtime. Merged PR 2208. Guard DOM tracking during server-side rendering." width="100%">
</picture></a>

Browser tracking setup assumed DOM and navigation APIs were available. I added environment guards and regression coverage so initialization handles server-side rendering. **[Read the merged fix →](https://github.com/amplitude/Amplitude-TypeScript/pull/2208)**

<a href="https://github.com/hslee16/Archy/pull/840"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/proof-archy-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/proof-archy-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/proof-archy-dark.svg">
  <img src="assets/workshop/proof-archy-light.svg" alt="Archy — Assemble once. Merged PR 840. Accumulate call lines, then convert once per edge." width="100%">
</picture></a>

I replaced repeated tuple copying with list accumulation and one conversion per call edge. The PR’s benchmark reports **21.10 s → 0.16 s** median graph assembly on a generated fixture with **80,000 calls to one dependency**, across three runs, **excluding parsing**. **[Read the fix and benchmark →](https://github.com/hslee16/Archy/pull/840)**

<details>
<summary>More merged work — interfaces, imports and tooling</summary>

- [Actual Budget #9564](https://github.com/actualbudget/actual/pull/9564) — Handle Quicken imports containing `U` records while preserving the amount from `T`.
- [Betaflight #5817](https://github.com/betaflight/betaflight-app/pull/5817) — Keep Blackbox Viewer actions usable on narrow screens, with toolbar regression tests.
- [AI Knowledge Explorer #1281](https://github.com/Shubhamsaboo/awesome-llm-apps/pull/1281) and [#1282](https://github.com/Shubhamsaboo/awesome-llm-apps/pull/1282) — Preserve uploads after failed extraction and retain full source text when expanding graph nodes.
- [PETL #823](https://github.com/petl-developers/petl/pull/823) — Check wheel and source-distribution installs in clean CI environments.
- [Kubernetes minikube #24163](https://github.com/kubernetes/minikube/pull/24163) — Make the GCP authentication example use a public image and wait for deployment.
- [jc #902](https://github.com/kellyjonbrazil/jc/pull/902) — Preserve leading spaces in filenames parsed from `wc` output.

</details>

[All merged contributions](https://github.com/search?q=is%3Apr+author%3Asshnox+is%3Apublic+-user%3Asshnox+is%3Amerged&type=pullrequests) · [In review](https://github.com/search?q=is%3Apr+author%3Asshnox+is%3Apublic+-user%3Asshnox+is%3Aopen&type=pullrequests)

<h2><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/section-projects-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/section-projects-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/section-projects-dark.svg">
  <img src="assets/workshop/section-projects-light.svg" alt="Selected projects" width="100%">
</picture></h2>

<a href="https://sshnox.github.io/transformer-lab/"><picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/workshop/feature-transformer-mobile-static-dark.svg">
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/workshop/feature-transformer-mobile-static-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/workshop/feature-transformer-static-dark.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/workshop/feature-transformer-static-light.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/feature-transformer-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/feature-transformer-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/feature-transformer-dark.svg">
  <img src="assets/workshop/feature-transformer-light.svg" alt="Transformer Lab — a visual teaching demo with six illustrative stages." width="100%">
</picture></a>

<a href="https://sshnox.github.io/transformer-lab/"><img src="assets/workshop/transformer-lab-preview.jpg" alt="Actual Transformer Lab interface: six pipeline stages, token cubes, and an attention panel with preset weights and a temperature control." width="100%"></a>

**Explore a Transformer, one stage at a time.** Orbit the CSS 3D pipeline, run an animated forward pass, and adjust an illustrative attention distribution. Built with JavaScript and CSS 3D; the weights are presets and the demo does not run a trained model.

**[Open the demo →](https://sshnox.github.io/transformer-lab/)** · [Explore the source](https://github.com/sshnox/transformer-lab)

<br>

<a href="https://github.com/sshnox/excise"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/feature-excise-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/feature-excise-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/feature-excise-dark.svg">
  <img src="assets/workshop/feature-excise-light.svg" alt="excise — local image metadata tool. Schematic: inspect metadata, choose what to remove, save a local copy." width="100%">
</picture></a>

**Inspect image metadata on your own device.** A single-file browser tool for inspecting and removing embedded image metadata, with no build step or image upload.

**[Explore the source →](https://github.com/sshnox/excise)** · [Run locally](https://github.com/sshnox/excise#run-locally)

<h2><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/section-workbench-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/section-workbench-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/section-workbench-dark.svg">
  <img src="assets/workshop/section-workbench-light.svg" alt="On the workbench" width="100%">
</picture></h2>

<a href="https://github.com/sshnox/Real-time-collaborative-markdown-editor"><picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/workshop/mdlive-mobile-static-dark.svg">
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/workshop/mdlive-mobile-static-light.svg">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/workshop/mdlive-static-dark.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/workshop/mdlive-static-light.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/mdlive-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/mdlive-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/mdlive-dark.svg">
  <img src="assets/workshop/mdlive-light.svg" alt="mdlive — a CRDT library for concurrent edits. Illustrative schematic; library implemented, editor and server planned." width="100%">
</picture></a>

**Concurrent edits. Shared state.** A TypeScript CRDT library for merging concurrent and offline edits, including operations that arrive out of order. I’m building it as the foundation of a collaborative Markdown editor.

**Stage:** library implemented; editor and server remain on the roadmap.

**[Explore the source →](https://github.com/sshnox/Real-time-collaborative-markdown-editor)** · [Design and limitations](https://github.com/sshnox/Real-time-collaborative-markdown-editor#design-notes--limitations)

<details>
<summary>More tools and experiments</summary>

- [gitflow](https://github.com/sshnox/CLI-git-workflow-automator) — A Go CLI for branch cleanup, interactive rebases and conventional commits.
- [ChatMeter](https://github.com/sshnox/chatmeter) — Pair manually recorded usage snapshots with local browser activity estimates.
- [Company Name Cleaner](https://github.com/sshnox/company-name-cleaner) — Normalize company names in CSV files before a CRM import.
- [Landmarks 3D](https://github.com/sshnox/landmarks-3d) — Explore landmarks built procedurally in Three.js.
- [Taskbell](https://github.com/sshnox/taskbell-clock) — A standalone task clock and countdown timer.
- [GitHub Stats](https://github.com/sshnox/github-stats) — Explore public repository activity and languages.

</details>

<h2><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/section-tools-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/section-tools-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/section-tools-dark.svg">
  <img src="assets/workshop/section-tools-light.svg" alt="Tools and working notes" width="100%">
</picture></h2>

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/toolkit-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/toolkit-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/toolkit-dark.svg">
  <img src="assets/workshop/toolkit-light.svg" alt="Tools I use: TypeScript, JavaScript, Python, Go, Rust, and Git." width="100%">
</picture>

I use TypeScript and JavaScript for browser tools, Python for data processing, and Go and Rust for systems work. I prefer keeping data on the user’s device when possible. For fixes, I try to reproduce the failure in a test before changing the implementation.

<details>
<summary>Public activity and how it is measured</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sshnox/sshnox/stats/github-stats.svg">
  <img src="https://raw.githubusercontent.com/sshnox/sshnox/stats/github-stats-light.svg" alt="Public repositories, stars on owned nonfork projects, and merged and open PRs in other owners’ public repositories. The card includes its snapshot date." width="420">
</picture>

Stars cover public repositories I own, excluding forks. PR counts cover public repositories outside my account. The [workflow](.github/workflows/profile-stats.yml) refreshes hourly and retains the last successful snapshot if a refresh fails.

</details>

If you’re building collaborative software, developer tools, or working through a stubborn bug, **[let’s talk](https://www.linkedin.com/in/sshnox/)**. You can also find me at [shoaibshah.tech](https://shoaibshah.tech/).

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/workshop/footer-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/workshop/footer-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/workshop/footer-dark.svg">
  <img src="assets/workshop/footer-light.svg" alt="SSHNOX — built in public. Tools, fixes, experiments." width="100%">
</picture>

