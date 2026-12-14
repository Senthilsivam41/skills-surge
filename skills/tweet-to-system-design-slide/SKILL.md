---
name: tweet-to-system-design-slide
description: Converts concise technical or system-design tweets into clean, 16:9 visual comparison slides (HTML/SVG) modeled on high-signal developer infographics.
---

# Tweet-to-Visual-Slide Skill

## Purpose
Transform punchy, high-signal engineering tweets (such as trade-off breakdowns, architecture comparisons, and interview cheat sheets) into a single, scannable **1280×720** presentation slide.

## 1. Content Extraction Schema
Parse the source tweet into four strict visual zones (target **≤ 50 words total** on the slide):

1. **Contrarian Hook (Slide Title, ≤ 8 words)**
   - Extract the opening stop-scroll statement.
   - *Example:* `"Stop Throwing More RAM at a Crashing Server"`
2. **Failure Mode Context (Subtitle, 1 short sentence)**
   - Summarize why the naive approach breaks under pressure.
   - *Example:* `"Upgrading a single machine hits hardware limits and creates a single point of failure."`
3. **Side-by-Side Architecture Comparison (2 Columns)**
   - **Left Column — Naive / Legacy Approach:** Label, simple SVG diagram, and 3 terse trade-off fragments (3–5 words each).
   - **Right Column — Modern / Resilient Approach:** Label, simple SVG diagram, and 3 terse trade-off fragments (3–5 words each).
4. **10-Second Takeaway (Bottom Callout Bar)**
   - Distill the closing rule-of-thumb or interview insight into one bold line.

## 2. Visual & Layout Rules
- **Canvas:** Fixed `1280px × 720px` (`16:9`), generous outer padding (`48px 64px`), zero scrollbars.
- **Color Roles:**
  - **Ground (60%):** Crisp off-white (`#F8FAFC`) with pure white (`#FFFFFF`) comparison cards.
  - **Primary Ink (30%):** Deep slate (`#0F172A`) for headlines; muted slate (`#475569`) for labels.
  - **Semantic Accents (10%):** Alert Coral (`#DC2626`) for bottlenecks/SPOF; Emerald (`#059669`) and Indigo (`#4F46E5`) for distributed resilience.
- **Diagramming:** Render lightweight inline `<svg>` block diagrams inside each column (e.g., *1 overloaded monolith box* vs. *1 Load Balancer distributing arrows to 3 server nodes*). Keep all text in HTML outside `<svg>`.
- **Typography:** Clean geometric sans-serif (`Inter` or `Plus Jakarta Sans`) + monospace (`JetBrains Mono`) for technical tags. Minimum body font size `18px`.

## 3. Reference Mapping (from @scooby_dooby07's Tweet)
- **Title:** Stop Throwing More RAM at a Crashing Server
- **Subtitle:** How modern backends survive traffic spikes in 10 seconds
- **Column A — Scale Up (Vertical):**
  - *Visual:* Single oversized server block (`CPU + RAM`) with red bottleneck indicator
  - *Points:* Bigger CPU & RAM · Expensive to maintain · Zero fault tolerance
- **Column B — Scale Out (Horizontal):**
  - *Visual:* Load Balancer routing traffic evenly across 3 server nodes
  - *Points:* Multiple smaller servers · Even traffic distribution · High fault tolerance
- **Takeaway:** Distribute load across nodes—never rely on one massive machine.
