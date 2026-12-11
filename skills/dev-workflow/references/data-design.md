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
- **Necessary access work:** Map each read/write to its consumer and required
  rows/columns. Select only what the operation needs; justify full-record reads or
  rereading data already available from an authorized result. Reuse safe known
  values or write-returned fields where sufficient; preserve necessary freshness,
  authorization and concurrency checks. Push applicable filtering, projection and
  pagination to the database instead of fetching everything and discarding it.
- **Useful work and cost:** Check per-item/N+1 queries, repeated lookups,
  full-record reloads after writes and redundant writes. Prefer suitable existing
  queries, set-based/batched work or write-returned values over extra round trips;
  fewer calls alone is not the goal. Evaluate database work, rows/bytes transferred,
  payload/storage growth, read/write/background amplification and retry cost per
  completed business outcome. Inspect actual query plans or representative
  query-count/load evidence where a consequential decision needs it; static code
  or fewer HTTP requests cannot establish runtime efficiency. Distinguish measured
  results, estimates and hypotheses; add no benchmark project for trivial work.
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
