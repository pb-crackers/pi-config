# Data-system design

Read for database, persistence, data-flow or distributed-operation changes. Apply
only the principles that affect this task's outcome; record concrete decisions
and verification in its existing spec/tickets. Do not turn this into a requirement
for a cache, queue, benchmark, new infrastructure or whole-system rewrite.

## Hard database-model policy

JSONB is permitted **only for genuinely flexible metadata whose internal fields
are not queried**. Stable or structured business data belongs in typed columns or
related tables. Filtering, joins, sorting, aggregation, constraints, authorization
and operational/business state must not depend on fields hidden in JSONB, even
when rarely queried. Fetching an opaque metadata object alongside its parent record
is distinct from querying inside it.

Indexes, generated columns, JSON instead of JSONB, or serialized text do not create
an exception. Before metadata becomes queried or business state, plan promotion
to typed structure and safe migration. This is the user's mandatory modeling
policy, not a claim PostgreSQL lacks JSON query/index capabilities. Historical
suggestions or general provider advice cannot override it. Apply it to this task's
design; do not automatically migrate unrelated existing schemas.

## Engineer from required behavior

- **Access and authority:** Identify actual reads/writes, selection/order/join
  patterns, cardinality and growth before modeling. Name the source of truth,
  invariants, transaction boundary and acceptable freshness/consistency. Ask about
  consequential missing expectations rather than imposing restrictive defaults.
- **Correct outcomes:** Define behavior under duplicate, out-of-order, partial and
  uncertain operations; identify replay safety, ownership and reconciliation.
  Follow actual provider guarantees, not assumed exactly-once delivery.
- **Useful work and cost:** Evaluate resources per completed business outcome,
  including database work, payload/storage growth, read/write/background
  amplification and failure/retry cost. Request counts alone may hide expensive
  work. Distinguish observations, estimates and hypotheses; measure only where a
  decision needs evidence.
- **Bounded pressure:** Plan resource/dependency protection, capacity and recovery
  using confirmed usage and platform limits. Prefer supported native mechanisms;
  avoid arbitrary caps or a new coordination layer without a demonstrated gap.
- **Caches and change:** Justify caches with freshness/invalidation/ownership and
  failure behavior. Prefer existing/platform capabilities and maintained tools.
  For migrations, preserve compatibility and in-flight work with explicit rollout,
  verification and recovery; code rollback does not restore changed data.

These are concise design lenses inspired by
[Designing Data-Intensive Applications](https://dataintensive.net/), not a substitute
for reading the book or task-specific research. Consult current official platform
contracts; [PostgreSQL's JSON documentation](https://www.postgresql.org/docs/current/datatype-json.html)
explains capabilities, while the policy above governs choices in this workflow.
