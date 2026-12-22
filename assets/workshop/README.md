# Workshop artwork

The profile uses a repository-local visual system: warm paper, charcoal, brass and teal, with original technical illustrations and outlined lettering.

## Assets

- Hero: original axonometric workstation and paired circuit-S signature.
- Proof panels: diagrams for three linked, merged contributions.
- Transformer Lab: an illustrative pipeline plate and an unedited screenshot of the live demo's attention panel, captured on 23 December 2026 (Pakistan time).
- excise: a labeled workflow schematic, not a screenshot.
- mdlive: an illustrative concurrent-edit diagram. The library is implemented; the editor and server are planned.
- Toolkit and chapter marks: original vector geometry and labels.

Desktop and mobile compositions are separate. Light/dark versions use the same content. Hero, Transformer and mdlive animations finish within five seconds, leave essential content visible throughout, and have explicit static alternatives selected for reduced motion. All SVGs are self-contained; no scripts, remote fonts or external image services are required.

## Rebuilding

The source generators are in ../../scripts:

- render_hero.py
- render_proof.py
- render_project_art.py
- render_feature_art.py (uses the shared SVG helper in render_project_art.py)

They require Python 3, fontTools and the URW Base35 OpenType fonts in /usr/share/fonts/opentype/urw-base35. Run the generators from the repository root. Committed SVGs need no build step.

The lettering uses URW Bookman Demi/DemiItalic, Nimbus Mono PS and Nimbus Sans. Upstream font project: https://github.com/ArtifexSoftware/urw-base35-fonts. Copyright 2015 URW Software; 2013–2014 (URW)++ Design & Development. The font source is distributed under AGPL-3 with its Font exception. Font software is not bundled here. See FONT-NOTICE.txt for the installed package's license notice.

The actual project screenshot is kept as its original JPEG. Internal contact sheets and raster proofs are not published.

## Content and maintenance

Keep project stages and PR links in the native README alongside the artwork. The Archy timing belongs to one PR-reported graph-assembly benchmark, not the application's total runtime. The profile stats renderer retains its existing metric definitions and writes light/dark cards to the stats branch.

