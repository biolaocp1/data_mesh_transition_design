# Data Mesh Transition Design

Recommended target:

**Domain-owned data products**
on top of a
**centrally operated self-service data platform**
with
**federated governance for cross-domain semantics and breaking changes**.

## Centralized capabilities
Keep central:
- catalog/search
- contract/schema registry
- lineage
- IAM/RBAC enforcement
- common data-quality telemetry
- standard storage/compute/orchestration primitives
- audit and FinOps
- global classification, privacy and retention policy
- interoperability and naming standards

These have network effects and should not be reinvented independently by every domain.

## Decentralized capabilities
Move to domains:
- semantic definitions
- pipeline implementation
- product roadmap
- source-specific quality rules
- incident response
- schema evolution proposals
- documentation
- domain-level cost ownership

## Federated decisions
Handle through a lightweight cross-domain council/RFC process:
- canonical shared entities
- breaking schema changes
- shared reference/master data
- cross-domain quality incidents
- sensitive-data use cases
- widely consumed product deprecation

## Interoperability and discovery
Require every product to publish a machine-readable contract containing owner, schema, semantic
types, compatibility mode, SLOs, classification, lineage, examples and deprecation policy.

Use one federated catalog even though ownership is decentralized.

## Data quality
Do not weaken the guarantee.

Central platform/governance owns:
- metric definitions
- minimum thresholds
- contract-test tooling
- quality-event schema
- observability
- certification/trust score

Domain teams own:
- business validation rules
- source anomaly detection
- remediation
- postmortems
- higher SLOs where required

## Transition
1. Baseline the current estate and hidden dependencies.
2. Build self-service platform capabilities before transferring ownership.
3. Pilot 2-3 capable domains and only a few products.
4. Run central and domain ownership in parallel during the pilot.
5. Expand only domains passing a readiness gate.
6. Retire central ownership product-by-product, not through a big-bang reorg.
7. Keep the central team as platform/governance enablers rather than pipeline owners.

## Readiness gate
A domain is not ready for full ownership if it lacks product ownership, engineering capability,
observability, schema discipline, on-call support, or security/privacy capability.

The executable model scores readiness and certifies individual data products.
