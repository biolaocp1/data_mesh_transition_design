
from data_mesh_design import *

def test_central_identity_governance_retained():
    assert any("identity" in x for x in architecture()["target_model"]["centralized"]["governance"])
def test_domain_owns_semantics():
    assert any("semantic" in x for x in architecture()["target_model"]["decentralized"]["domain_ownership"])
def test_breaking_changes_are_federated():
    assert any("breaking schema" in x for x in architecture()["target_model"]["federated"]["shared_decisions"])
def test_single_catalog():
    assert "single federated catalog" in interoperability_contract()["discoverability"]
def test_contract_tests():
    assert any("contract tests" in x for x in interoperability_contract()["technical_rules"])
def test_quality_measurement_central():
    assert any("common definitions" in x for x in quality_model()["central_guarantees"])
def test_quality_accountability_domain():
    assert any("root-cause" in x for x in quality_model()["domain_guarantees"])
def test_certification_rejects_weak_product():
    p=DataProductContract("x","d","t","s","1",30,98,99.5,99.5,"internal")
    assert not product_certification(p)["certified"]
def test_certification_accepts_good_product():
    p=DataProductContract("x","d","t","s","1",30,99.9,99.9,99.9,"internal")
    assert product_certification(p)["certified"]
def test_observability_gap_blocks_domain():
    r=DomainReadiness("d",4,4,2,4,3,4,4,4)
    d=readiness_decision(r)
    assert d["decision"]=="not_ready" and any("observability" in x for x in d["blockers"])
def test_strong_domain_ready():
    r=DomainReadiness("d",5,4,4,4,4,4,4,4)
    assert readiness_decision(r)["decision"]=="ready_for_full_ownership"
def test_pilot_before_federation():
    t=list(transition_plan())
    assert t.index("phase_2_pilot_domains")<t.index("phase_3_federate")
def test_product_by_product_transition():
    assert any("product-by-product" in x for x in transition_plan()["phase_3_federate"]["actions"])
def test_platform_foundation_exists():
    assert "phase_1_platform_foundation" in transition_plan()
def test_antipattern_incompatible_stacks():
    assert any("incompatible" in x for x in anti_patterns())
def test_success_metrics_include_quality_and_mttr():
    s=architecture()["success_metrics"]
    assert any("quality" in x.lower() for x in s)
    assert any("MTTR" in x for x in s)
def test_demo_has_mixed_readiness():
    decisions={x["decision"] for x in controlled_demo()["domain_readiness"]}
    assert "ready_for_full_ownership" in decisions and "not_ready" in decisions
