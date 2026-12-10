# Code design for the assigned outcome

Read when planning, implementing or reviewing code changes. Alongside Ponytail's
scope/simplicity discipline, apply relevant principles in the connected changed
paths. Do not add patterns, layers, refactors or generic hardening merely to satisfy
this reference.

- Keep responsibilities cohesive and ownership clear. Follow suitable existing
  conventions; isolate a boundary when it removes concrete duplication or coupled
  change, not to anticipate hypothetical reuse.
- Make state transitions, side effects and failure outcomes explicit. Validate
  inputs at trust boundaries and preserve typed contracts, authorization and
  domain invariants. Do not hide failure behind a success-shaped return.
- Own async work and transactions deliberately: completion, cancellation, partial
  failure, replay and cleanup must match the operation's contract. Avoid detached
  work or a transaction that implies guarantees an external side effect lacks.
- Bound queries, resources and recovery according to actual workload and provider
  guidance. Check existing retries before adding another layer. Prefer explicit
  batching/query plans to unbounded loops or accidental per-item remote work.
- Verify meaningful behavior and invariants, including relevant failure/recovery
  paths. Tests should catch incorrect outcomes rather than mirror implementation.
  Make small safe refactors with affected callers/tests; delete superseded paths
  once compatibility and the replacement are verified.

Planning turns relevant principles into concrete contracts and checks; tickets
carry those decisions; workers implement and return observed evidence. Reviewers
report supported defects in scope, not abstract style preferences. No universal
function length, mandatory class/pattern, or abstraction quota applies.

Concise references: [Beck's simple-design rules](https://martinfowler.com/bliki/BeckDesignRules.html)
and [Fowler's Refactoring](https://martinfowler.com/books/refactoring.html).
These summaries do not claim to reproduce or replace the books. Consult current
language/framework/provider documentation for the actual implementation contracts.
