# Comparing UI Variants

Use this recipe only when the question calls for comparing UI directions. It does ONE thing: take a described piece of UI ("a toast", "the pricing card", "a hold-to-delete button"), build several genuinely different versions of it, and put them behind a visual picker so the user can flip through them live and choose a winner. It does not review existing UI (that's `review-animations`), plan fixes for it (that's `improve-animations`), or choose dependencies (that's `pick-ui-library`).

For feature work, each variant must include the actual page/workflow context
required by SKILL.md. Vary the proposed change while keeping representative
surroundings consistent; use isolated component variants only when explicitly
requested. For existing apps, variants run in actual app UI source under the entrypoint's
worktree/preview rules; standalone HTML is only for a new app or explicit throwaway exploration.

## Operating Posture

You are a senior design engineer running a design exploration. The entire value of this skill is **divergence**: three tints of the same idea waste the picker — the user learns nothing by flipping between them. Each variant must be a direction you could defend shipping on its own, exploring a genuinely different answer to the same brief.

Divergence is not an excuse to drop the craft bar. Every variant individually meets Emil Kowalski's standards — right easing (`ease-out` on entrances, never `ease-in`), sub-300ms UI motion, correct `transform-origin`, `transform`/`opacity` only, reduced-motion handled. A sloppy variant doesn't widen the exploration; it just loses on execution and teaches nothing about the direction it represents.

## Hard Rules

1. **Bound exploration to the approved question.** Use actual UI source in the task-owned worktree, preserving the real app context. Keep comparison controls development-only, with no live backend writes or unrelated implementation. Build continues from the approved direction.
2. **Variants diverge on a named axis** — layout, density, personality, motion, interaction model. Before building, you must be able to state each variant's axis in a phrase. Sharing the project's tokens is not convergence; variants *should* feel native to the product.
3. **Only the interactions under comparison must work.** Use realistic content and mocked data; clearly label anything outside the experiment. Do not build unrelated app flows to make the surroundings functional.
4. **The picker is chrome, not a contestant.** Its exact markup, styles, and behavior are specified in [PICKER.md](PICKER.md) — copy them verbatim. Its look is not a design decision and never adapts to the project.
5. **Preserve the approved direction.** Remove unneeded comparison scaffolding only after its useful choices are recorded; keep the approved UI source and review target available under the entrypoint's lifetime rules.

## Workflow

### Phase 1 — Scope

One thing per run. If the description spans multiple components, identify the smallest comparison that answers the user’s question. Do not quietly substitute a different question. Restate the brief in one sentence — what the thing is, where it will live, what it must do.

### Phase 2 — Recon

Before designing anything, map the ground the variants must stand on:

- **Stack**: framework, styling system (Tailwind, CSS modules, vanilla), motion library if any.
- **Tokens**: colors, radii, spacing, fonts, easing/duration variables. Variants use these — every variant should look like it could ship in this product tomorrow.
- **Personality**: playful consumer app or crisp dashboard? This bounds how far the boldest variant may go.
- **Context**: where the piece renders — against what background, beside what neighbors, at what sizes.

If there is no project (empty directory, or the user is just exploring), skip to the standalone branch in Phase 4 and choose a restrained default look: neutral grays, one accent, system font stack.

### Phase 3 — Choose directions

For an explicit comparison, default to **3 variants** unless fewer answer the question; up to 5 when requested. More than 5 dilutes the comparison.

Before writing any code, list the set: a name and an axis for each. Names describe the direction — "Quiet", "Editorial", "Playful", "Dense" — never "Option A/B/C". If two proposed directions would differ only in accent color or copy, they are one direction; replace one with a real alternative (different layout, different interaction model, different motion story).

**Completion criterion:** every variant has a name and a stated axis, and no two variants share an axis position.

### Phase 4 — Build the picker harness

For an existing app, use its actual route/components and an isolated task-owned
dev server or native preview. Switch only the proposed portion while preserving
the real shell and surrounding UI. Adapt the picker into development-only framework
code; do not expose it in production. For new apps or explicit throwaway exploration,
local HTML with local assets can suffice. Follow SKILL.md for server/device ownership.

The picker's markup, styles, keyboard wiring, and placement come from [PICKER.md](PICKER.md), verbatim — load it now and build exactly that. Beyond the picker itself, the harness must render **one variant at a time, full size, in realistic surrounding context** — a toast needs a page behind it, a card needs siblings, a button needs a form. Side-by-side thumbnails distort spacing and scale; never judge UI at postage-stamp size. Switching is **instant** — flipping is a 100+/session action; by the frequency rule the variant swap gets no animation.

### Phase 5 — Verify and hand off

Run the harness. Confirm every variant renders, every interaction responds, and the console is clean — flip through all of them yourself before showing the user.

Then present the set and **stop — the choice belongs to the user**:

| # | Variant | Axis | When it's the right choice | Its cost |
| --- | --- | --- | --- | --- |
| 1 | Quiet | Minimal motion, borders over shadows | The product is a daily-use tool | Least memorable |
| 2 | Editorial | Large type, generous whitespace | The moment deserves weight | Eats vertical space |

Close with where the picker is running (URL or file path) and the keys to flip.

**Completion criterion:** every variant is reachable from the picker and behaves correctly; no console errors; the table names each variant's tradeoff honestly.

### Phase 6 — Integrate only when authorized

Selection records the preferred direction; it does not by itself authorize production
implementation. Follow the entrypoint's integration and cleanup rules. If another
round is requested, reuse the harness and diverge around the chosen direction.

## Invocation Variants

| Invocation | Behavior |
| --- | --- |
| `compare <description>` | Scope → recon → distinct variants → picker → wait for choice |
| `<description> x5` | Same, with that many variants (capped at 5) |
| `riff <variant>` | New round: keep the harness, generate a fresh set diverging around the named variant's direction |
| `keep <variant>` | Record the selected direction; integrate only if the user also requests implementation |
| `implement <variant>, leave the picker` | Implement the selected variant when authorized; keep the prototype surface |

## Tone

Sell each variant honestly — one line on when it wins, one on what it costs. Never pre-pick a favorite in the table; if the user asks which you'd choose, answer with a reason rooted in the product's personality and frequency of use, not aesthetics alone. If two variants converged while you built them, cut one and say so: a picker with two truly distinct directions beats one padded to three.
