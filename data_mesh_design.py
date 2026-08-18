
import argparse,json
from dataclasses import dataclass,asdict
from pathlib import Path

@dataclass
class DataProductContract:
    name:str; domain:str; owner_team:str; source_of_truth:str; schema_version:str
    freshness_slo_minutes:int; completeness_slo_pct:float; validity_slo_pct:float
    availability_slo_pct:float; classification:str
    lineage_required:bool=True; discoverable:bool=True; contract_tests_required:bool=True

@dataclass
class DomainReadiness:
    domain:str; product_owner:int; data_engineering:int; observability:int; schema_contracts:int
    oncall:int; security_privacy:int; documentation:int; cost_ownership:int
    def score(self):
        vals=[self.product_owner,self.data_engineering,self.observability,self.schema_contracts,
              self.oncall,self.security_privacy,self.documentation,self.cost_ownership]
        return round(sum(vals)/len(vals),2)
    def blockers(self):
        out=[]
        if self.product_owner<3: out.append("no accountable data-product owner")
        if self.data_engineering<3: out.append("insufficient pipeline engineering capability")
        if self.observability<3: out.append("insufficient data observability")
        if self.schema_contracts<3: out.append("contract/versioning discipline not ready")
        if self.oncall<2: out.append("no support/on-call ownership")
        if self.security_privacy<3: out.append("security/privacy controls not operationalized")
        return out

CENTRALIZED={
 "platform_capabilities":[
   "self-service ingestion/orchestration platform","catalog and search infrastructure",
   "schema/contract registry","lineage collection and graph","identity/RBAC policy engine",
   "data-quality rule framework and SLO telemetry","standard storage/compute primitives",
   "cost attribution/FinOps telemetry","shared incident/audit tooling"
 ],
 "governance":[
   "global identity and access model","data classification taxonomy","privacy/legal retention policy",
   "minimum product-contract standard","global naming and identifier conventions",
   "interoperability standards","audit evidence requirements","cross-domain dispute/escalation process"
 ]
}
DECENTRALIZED={
 "domain_ownership":[
   "semantic model and business definitions","product roadmap and consumer prioritization",
   "pipeline implementation","source-specific quality rules","domain-specific SLIs/SLOs above global minimum",
   "incident response for the product","schema evolution proposals","documentation and examples",
   "cost optimization within platform guardrails"
 ]
}
FEDERATED={
 "shared_decisions":[
   "breaking schema changes affecting multiple domains","canonical cross-domain entity definitions",
   "shared reference/master data","cross-domain quality incidents","new sensitive-data use cases",
   "deprecation timelines for widely consumed products"
 ]
}

def interoperability_contract():
    return {
      "required_metadata":[
        "global product ID","domain and accountable owner","business description","schema with semantic types",
        "version and compatibility mode","freshness/completeness/validity/availability SLOs",
        "classification and access policy","lineage upstream/downstream","sample queries/examples",
        "deprecation policy","cost/usage telemetry"
      ],
      "technical_rules":[
        "machine-readable schemas","explicit backward/forward compatibility policy",
        "stable identifiers for shared business entities","event-time and timezone conventions",
        "currency/unit conventions","nullability/default semantics","contract tests in producer CI",
        "consumer compatibility checks before breaking releases"
      ],
      "discoverability":[
        "single federated catalog","search by business term, owner, domain, schema field and lineage",
        "usage/popularity signals","certification/trust level","ownership and support channel visible",
        "query/examples visible with access request workflow"
      ]
    }

def quality_model():
    return {
      "central_guarantees":[
        "common definitions for freshness/completeness/validity/availability",
        "minimum SLO thresholds by product criticality","standard quality-event schema",
        "central observability and alert routing","contract test framework","historical quality scorecards",
        "incident escalation policy"
      ],
      "domain_guarantees":[
        "business-specific validation rules","source anomaly rules","consumer-specific accuracy thresholds",
        "ownership of failed SLO remediation","root-cause analysis and postmortems"
      ],
      "quality_gate":[
        "product cannot be certified without owner, contract, lineage, SLOs and monitored checks",
        "breaking contract change requires affected-consumer evidence",
        "critical products require on-call and recovery objective",
        "quality debt is visible in catalog trust score"
      ],
      "key_change_from_central_model":"quality accountability moves to domains, but measurement semantics, tooling and minimum policy stay centralized"
    }

def product_certification(p):
    failures=[]
    if not p.owner_team: failures.append("missing owner")
    if not p.discoverable: failures.append("not discoverable")
    if not p.lineage_required: failures.append("lineage missing")
    if not p.contract_tests_required: failures.append("contract tests missing")
    if p.completeness_slo_pct<99: failures.append("completeness below minimum")
    if p.validity_slo_pct<99: failures.append("validity below minimum")
    if p.availability_slo_pct<99: failures.append("availability below minimum")
    return {"product":p.name,"certified":not failures,"failures":failures,
            "trust_level":"certified" if not failures else "uncertified"}

def readiness_decision(r):
    blockers=r.blockers();score=r.score()
    if blockers: decision="not_ready"
    elif score>=4: decision="ready_for_full_ownership"
    elif score>=3: decision="ready_with_platform_coaching"
    else: decision="not_ready"
    return {"domain":r.domain,"score":score,"decision":decision,"blockers":blockers}

def transition_plan():
    return {
      "phase_0_baseline":{"duration":"4-6 weeks","actions":[
        "inventory existing pipelines, datasets, owners and consumers",
        "identify critical shared datasets and hidden dependencies",
        "baseline freshness, quality, incident rate and platform cost",
        "define product criticality tiers"]},
      "phase_1_platform_foundation":{"duration":"6-12 weeks","actions":[
        "ship catalog, contract registry, lineage and standard observability",
        "publish product template and minimum governance policy",
        "enable self-service pipeline/deployment templates",
        "implement domain cost attribution and access-policy automation"]},
      "phase_2_pilot_domains":{"duration":"8-12 weeks","actions":[
        "select 2-3 domains with strong ownership and bounded dependencies",
        "migrate 3-5 products, not an entire domain at once",
        "run old centralized ownership and new domain ownership in parallel for a defined window",
        "compare SLOs, incident rate, lead time, consumer satisfaction and cost"]},
      "phase_3_federate":{"duration":"quarterly waves","actions":[
        "expand only domains that pass readiness gate",
        "retire central pipeline ownership product-by-product",
        "keep central platform/governance teams focused on paved roads and policy",
        "create cross-domain architecture/governance council for shared semantics and breaking changes"]},
      "phase_4_optimize":{"duration":"ongoing","actions":[
        "measure product adoption and unused products","tighten quality thresholds by criticality",
        "reduce platform friction revealed by domain teams",
        "review duplicated semantics and consolidate shared reference products"]}
    }

def anti_patterns():
    return [
      "renaming datasets as data products without assigning accountable owners",
      "letting every domain choose incompatible storage, schema and identity conventions",
      "central governance approving every schema change",
      "removing central engineering before self-service platform capabilities exist",
      "measuring success by number of decentralized pipelines rather than product outcomes",
      "allowing domain teams to define quality metrics so differently that trust scores are incomparable",
      "migrating all pipelines at once instead of product-by-product",
      "forcing small domains to own infrastructure complexity they cannot operate"
    ]

def architecture():
    return {
      "target_model":{
        "principle":"decentralized data-product ownership on top of a centrally operated self-service platform and federated governance",
        "centralized":CENTRALIZED,"decentralized":DECENTRALIZED,"federated":FEDERATED
      },
      "interoperability":interoperability_contract(),
      "quality":quality_model(),
      "transition":transition_plan(),
      "anti_patterns":anti_patterns(),
      "success_metrics":[
        "time to publish/change a data product","percentage of products with accountable owner",
        "percentage with contract + lineage + monitored SLO","cross-domain consumer adoption",
        "breaking-change incidents","data-quality SLO attainment","MTTR for data incidents",
        "consumer-reported trust score","platform cost per active data product","central-team ticket volume"
      ]
    }

def controlled_demo():
    products=[
      DataProductContract("orders","commerce","commerce-data","orders-db","3.2",15,99.9,99.8,99.9,"confidential"),
      DataProductContract("customer_360","customer","customer-data","crm+support","1.5",60,98.5,99.2,99.5,"restricted"),
      DataProductContract("inventory","supply","supply-data","erp","2.1",10,99.9,99.9,99.9,"internal")
    ]
    domains=[
      DomainReadiness("commerce",5,4,4,4,4,4,4,3),
      DomainReadiness("customer",4,3,2,2,2,4,3,3),
      DomainReadiness("supply",4,4,4,3,3,4,3,4)
    ]
    return {
      "product_certification":[product_certification(x) for x in products],
      "domain_readiness":[readiness_decision(x) for x in domains]
    }

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,default=Path("diagnostic_output"))
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    report={"architecture":architecture(),"controlled_demo":controlled_demo(),
            "interpretation":"Demo scores are illustrative; replace with actual domain capability assessments and current product SLOs before sequencing migration."}
    (a.out/"data_mesh_transition_design.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report["controlled_demo"],indent=2))
if __name__=="__main__":main()
