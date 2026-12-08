---
name: ui-sdk
description: >
  Plan and build web UI with installed @ui-sdk components and project-styled
  wrappers. Use when UI SDK is installed or requested; read matching-version
  component, styling and responsive-popup docs before choosing custom behavior.
---

# UI SDK

Read [upstream guidance](UPSTREAM_SKILL.md) for component paths, matching-version
documentation and framework APIs, then only the applicable references. Preserve
the app's design system and existing styled wrappers over generic styling choices.

Within dev-workflow, use ../dev-workflow/references/ui-planning.md: Planning names
actual reused components, supported responsive props, states and token mapping;
Build verifies them. Review installed-version popup/styling docs, including
presentation="auto" where supported and SDK-drawn chevrons before adding icons.

Planning may edit bounded actual UI source for the task-owned preview under the
shared UI-planning rules; new dependencies remain explicit plan decisions. SDK use does not
imply registering agent tools, WebMCP, exposed app actions or new hosted services;
those require their own task scope. Preserve the parent's plan/Build/UAT authority.
