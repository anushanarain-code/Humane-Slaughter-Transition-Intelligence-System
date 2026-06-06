# app.py

import streamlit as st

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Humane Slaughter Transition Intelligence System",
    layout="wide"
)

# =========================================================
# TITLE
# =========================================================

st.title("Humane Slaughter Transition Intelligence System")

st.markdown("""
Constraint-aware decision-support prototype for identifying:

- humane slaughter transition bottlenecks
- dominant operational constraints
- intervention leverage points
- actor-specific strategy pathways

This prototype is rule-based, transparent, and non-predictive.
""")

st.divider()


# =========================================================
# SIDEBAR INPUTS
# =========================================================

with st.sidebar:

    st.header("Production Context")

    species = st.selectbox(
        "Species",
        ["Carp", "Tilapia", "Salmon", "Shrimp"]
    )

    geography = st.selectbox(
        "Geography",
        ["India", "Southeast Asia", "Norway", "Chile"]
    )

    production_scale = st.selectbox(
        "Production Scale",
        ["Small-scale", "Medium-scale", "Industrial"]
    )

    export_orientation = st.selectbox(
        "Export Orientation",
        ["None", "Moderate", "High"]
    )

    retailer_pressure = st.selectbox(
        "Retailer / Market Pressure",
        ["Low", "Moderate", "High"]
    )

    st.divider()

    st.header("Operational Conditions")

    slaughter_method = st.selectbox(
        "Current Slaughter Method",
        [
            "No Stunning",
            "Live Icing",
            "Percussive Stunning",
            "Electrical Stunning"
        ]
    )

    electricity = st.selectbox(
        "Electricity Reliability",
        ["Poor", "Moderate", "Reliable"]
    )

    cold_chain = st.selectbox(
        "Cold Chain Availability",
        ["Low", "Moderate", "High"]
    )

    equipment_access = st.selectbox(
        "Humane Stunning Equipment Access",
        ["None", "Limited", "Available"]
    )

    workforce_training = st.selectbox(
        "Workforce Training Capacity",
        ["Low", "Moderate", "High"]
    )

    processing_standardization = st.selectbox(
        "Processing Standardization",
        ["Low", "Moderate", "High"]
    )

    vessel_limitations = st.selectbox(
        "Vessel / Facility Constraints",
        ["Severe", "Moderate", "Minimal"]
    )

    st.divider()

    st.header("Governance Conditions")

    processing_type = st.selectbox(
        "Processing Structure",
        ["Informal", "Mixed", "Formal"]
    )

    enforcement = st.selectbox(
        "Enforcement Capacity",
        ["Weak", "Moderate", "Strong"]
    )

    inspection_coverage = st.selectbox(
        "Inspection Coverage",
        ["Low", "Moderate", "High"]
    )

    traceability = st.selectbox(
        "Supply Chain Traceability",
        ["Low", "Moderate", "High"]
    )

    st.divider()

    st.header("Strategic Lens")

    target_actor = st.selectbox(
        "Target Actor",
        ["NGO", "Policymaker", "Processor", "Retailer", "Funder"]
    )

# =========================================================
# WELFARE SEVERITY
# =========================================================

welfare_score = 0

method_scores = {
    "No Stunning": 5,
    "Live Icing": 4,
    "Percussive Stunning": 2,
    "Electrical Stunning": 1
}

welfare_score += method_scores[slaughter_method]

if processing_type == "Informal":
    welfare_score += 2

if processing_standardization == "Low":
    welfare_score += 2

if workforce_training == "Low":
    welfare_score += 1

if production_scale == "Industrial":
    welfare_score += 1

# Welfare label

if welfare_score <= 4:
    welfare_label = "LOW"

elif welfare_score <= 7:
    welfare_label = "MODERATE"

elif welfare_score <= 10:
    welfare_label = "HIGH"

else:
    welfare_label = "EXTREME"

# =========================================================
# CONSTRAINT ANALYSIS
# =========================================================

constraint_scores = {}

# Infrastructure constraint

infra_constraint = 0

if electricity == "Poor":
    infra_constraint += 3

elif electricity == "Moderate":
    infra_constraint += 1

if cold_chain == "Low":
    infra_constraint += 2

if equipment_access == "None":
    infra_constraint += 3

elif equipment_access == "Limited":
    infra_constraint += 1

constraint_scores["Infrastructure"] = infra_constraint

# Governance constraint

governance_constraint = 0

if enforcement == "Weak":
    governance_constraint += 3

elif enforcement == "Moderate":
    governance_constraint += 1

if inspection_coverage == "Low":
    governance_constraint += 2

if traceability == "Low":
    governance_constraint += 2

constraint_scores["Governance"] = governance_constraint

# Operational constraint

operational_constraint = 0

if workforce_training == "Low":
    operational_constraint += 3

elif workforce_training == "Moderate":
    operational_constraint += 1

if processing_standardization == "Low":
    operational_constraint += 3

elif processing_standardization == "Moderate":
    operational_constraint += 1

if vessel_limitations == "Severe":
    operational_constraint += 2

constraint_scores["Operational"] = operational_constraint

# Economic constraint

economic_constraint = 0

if export_orientation == "None":
    economic_constraint += 2

if retailer_pressure == "Low":
    economic_constraint += 2

if production_scale == "Small-scale":
    economic_constraint += 2

constraint_scores["Economic"] = economic_constraint

# Social/system constraint

social_constraint = 0

if processing_type == "Informal":
    social_constraint += 4

elif processing_type == "Mixed":
    social_constraint += 2

if production_scale == "Small-scale":
    social_constraint += 2

constraint_scores["System Fragmentation"] = social_constraint

# =========================================================
# SCENARIO PLAUSIBILITY CHECKS
# =========================================================

scenario_mismatches = []

mismatch_score = 0

# Species-Geography Plausibility

if species == "Salmon" and geography == "India":

    scenario_mismatches.append(
        "Salmon production is uncommon in India and may represent a hypothetical scenario."
    )

    mismatch_score += 3

if species == "Carp" and geography == "Norway":

    scenario_mismatches.append(
        "Carp production is uncommon in Norway."
    )

    mismatch_score += 2

if species == "Shrimp" and geography == "Norway":

    scenario_mismatches.append(
        "Shrimp aquaculture is limited in Norway."
    )

    mismatch_score += 2

# Operational Contradictions

if slaughter_method == "Electrical Stunning" and equipment_access == "None":

    scenario_mismatches.append(
        "Electrical stunning selected despite no equipment access."
    )

    mismatch_score += 4

# Governance Contradictions

if processing_type == "Informal" and traceability == "High":

    scenario_mismatches.append(
        "Highly traceable supply chains are uncommon in highly informal systems."
    )

    mismatch_score += 2

# Capability Contradictions

if workforce_training == "High" and processing_standardization == "Low":

    scenario_mismatches.append(
        "High workforce capability combined with low process standardization may indicate inconsistency."
    )

    mismatch_score += 1

# Severity

if mismatch_score == 0:

    mismatch_label = "None"

elif mismatch_score <= 2:

    mismatch_label = "Low"

elif mismatch_score <= 5:

    mismatch_label = "Moderate"

else:

    mismatch_label = "High"

# =========================================================
# SCENARIO PLAUSIBILITY
# =========================================================

st.subheader("Scenario Plausibility Assessment")

if mismatch_label == "None":

    st.success(
        "No major scenario inconsistencies detected."
    )

else:

    st.warning(
        f"{mismatch_label} plausibility concerns detected."
    )

    for item in scenario_mismatches:

        st.write(f"- {item}")

# =========================================================
# DOMINANT CONSTRAINT
# =========================================================

dominant_constraint = max(
    constraint_scores,
    key=constraint_scores.get
)

# =========================================================
# TRANSITION ARCHETYPE
# =========================================================

if dominant_constraint == "Infrastructure":

    archetype = "Infrastructure-Limited Transition"

elif dominant_constraint == "Governance":

    archetype = "Governance-Limited Transition"

elif dominant_constraint == "Operational":

    archetype = "Operational Capability Gap"

elif dominant_constraint == "Economic":

    archetype = "Incentive-Constrained Transition"

else:

    archetype = "Fragmented Informal System"

dominant_constraint_score = constraint_scores[dominant_constraint]

# =========================================================
# TRANSITION FEASIBILITY
# =========================================================

feasibility_score = 0

# Positive drivers

if electricity == "Reliable":
    feasibility_score += 2

if cold_chain == "High":
    feasibility_score += 2

if equipment_access == "Available":
    feasibility_score += 2

if workforce_training == "High":
    feasibility_score += 2

if processing_standardization == "High":
    feasibility_score += 2

if enforcement == "Strong":
    feasibility_score += 2

if traceability == "High":
    feasibility_score += 1

if export_orientation == "High":
    feasibility_score += 2

# Negative drivers

feasibility_score -= dominant_constraint_score

# Feasibility label

if feasibility_score <= 1:
    feasibility_label = "LOW"

elif feasibility_score <= 6:
    feasibility_label = "MEDIUM"

else:
    feasibility_label = "HIGH"

# =========================================================
# IMPLEMENTATION DIFFICULTY
# =========================================================

difficulty_score = dominant_constraint_score

if slaughter_method == "No Stunning":
    difficulty_score += 2

if processing_type == "Informal":
    difficulty_score += 2

if production_scale == "Small-scale":
    difficulty_score += 1

if difficulty_score <= 4:
    difficulty_label = "LOW"

elif difficulty_score <= 8:
    difficulty_label = "MEDIUM"

else:
    difficulty_label = "HIGH"

# =========================================================
# INTERVENTION ENGINE
# =========================================================

if dominant_constraint == "Infrastructure":

    intervention = """
Primary leverage likely exists through infrastructure transition support.

Potential pathways:
- electricity stabilization
- cold-chain investment
- processing upgrades
- humane stunning equipment access
"""

    strategic_implication = """
Infrastructure instability appears to be the binding constraint.
Regulatory pressure alone is unlikely to produce scalable adoption
under current operational conditions.
"""

elif dominant_constraint == "Governance":

    intervention = """
Primary leverage likely exists through governance strengthening.

Potential pathways:
- inspection expansion
- traceability systems
- phased regulation
- compliance incentives
"""

    strategic_implication = """
Weak enforcement and oversight capacity appear to reduce
implementation credibility and transition consistency.
"""

elif dominant_constraint == "Operational":

    intervention = """
Primary leverage likely exists through operational transition support.

Potential pathways:
- workforce training
- standard operating procedures
- processor pilots
- phased implementation models
"""

    strategic_implication = """
Operational inconsistency appears to be preventing reliable
humane slaughter implementation.
"""

elif dominant_constraint == "Economic":

    intervention = """
Primary leverage likely exists through market and incentive structures.

Potential pathways:
- retailer procurement standards
- export certification
- processor incentives
- transition subsidies
"""

    strategic_implication = """
Current economic incentives appear insufficient to drive
voluntary transition adoption.
"""

else:

    intervention = """
Primary leverage likely exists through coordinated system transition.

Potential pathways:
- cluster-based pilots
- gradual formalization
- cooperative implementation
- stakeholder coordination
"""

    strategic_implication = """
Fragmented processing systems appear to create transition lock-in,
reducing coordinated adoption capacity.
"""

# =========================================================
# TRANSITION SEQUENCING
# =========================================================

if dominant_constraint == "Infrastructure":

    sequencing = """
1. Stabilize enabling infrastructure
2. Improve processing conditions
3. Pilot humane slaughter systems
4. Scale implementation
"""

elif dominant_constraint == "Governance":

    sequencing = """
1. Establish voluntary standards
2. Improve traceability
3. Expand inspections
4. Formalize compliance pathways
"""

elif dominant_constraint == "Operational":

    sequencing = """
1. Workforce training
2. Standard operating procedures
3. Processor pilots
4. Wider implementation
"""

elif dominant_constraint == "Economic":

    sequencing = """
1. Create market incentives
2. Demonstrate economic value
3. Introduce certification mechanisms
4. Scale adoption
"""

else:

    sequencing = """
1. Identify tractable transition clusters
2. Build stakeholder coordination
3. Formalize implementation pathways
4. Scale interventions
"""

# =========================================================
# ACTOR STRATEGIES
# =========================================================

actor_strategy = {

    "NGO": """
- Conduct demonstration pilots
- Identify tractable transition clusters
- Build implementation evidence
- Support standards advocacy
""",

    "Policymaker": """
- Develop phased implementation frameworks
- Expand inspection systems
- Support transition infrastructure
- Improve traceability systems
""",

    "Processor": """
- Pilot operational upgrades
- Improve slaughter consistency
- Invest in workforce capability
- Assess transition feasibility
""",

    "Retailer": """
- Introduce welfare procurement requirements
- Build supplier transition incentives
- Support certification pathways
- Increase market pressure
""",

    "Funder": """
- Support scalable pilot models
- Fund implementation research
- Back infrastructure transition
- Enable coordination initiatives
"""
}

# =========================================================
# MAIN DASHBOARD
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Welfare Severity", welfare_label)

with col2:
    st.metric("Transition Feasibility", feasibility_label)

with col3:
    st.metric("Implementation Difficulty", difficulty_label)

st.divider()

# =========================================================
# TRANSITION ARCHETYPE
# =========================================================

st.subheader("Transition Archetype")

st.info(archetype)

# =========================================================
# DOMINANT CONSTRAINT
# =========================================================

st.subheader("Dominant Constraint")

st.error(
    f"{dominant_constraint} constraints appear to be the "
    f"primary barrier to humane slaughter transition."
)

# =========================================================
# CONSTRAINT BREAKDOWN
# =========================================================

st.subheader("Constraint Breakdown")

for constraint, score in constraint_scores.items():

    normalized = min(score / 10, 1.0)

    st.write(f"**{constraint}**")

    st.progress(normalized)

    st.caption(f"Constraint severity score: {score}")

# =========================================================
# STRATEGIC IMPLICATION
# =========================================================

st.subheader("Strategic Implication")

st.info(strategic_implication)

# =========================================================
# INTERVENTION PATHWAY
# =========================================================

st.subheader("Highest-Leverage Intervention Pathway")

st.success(intervention)

# =========================================================
# ACTOR STRATEGY
# =========================================================

st.subheader(f"{target_actor} Strategy Pathway")

st.markdown(actor_strategy[target_actor])

# =========================================================
# TRANSITION SEQUENCE
# =========================================================

st.subheader("Suggested Transition Sequence")

st.markdown(sequencing)

# =========================================================
# TRANSITION FLOW
# =========================================================

st.subheader("Illustrative Transition Pathway")

st.markdown("""
Current System Conditions  
↓  
Binding Constraint Identification  
↓  
Minimum Viable Intervention  
↓  
Operational & Governance Upgrades  
↓  
Standardization & Incentive Alignment  
↓  
Humane Slaughter Transition
""")

# =========================================================
# REASONING TRACE
# =========================================================

with st.expander("Reasoning Trace & Transparency"):

    st.markdown(f"""
### Welfare Score

**{welfare_score}**

### Feasibility Score

**{feasibility_score}**

### Dominant Constraint

**{dominant_constraint}**

### Archetype

**{archetype}**

### Scenario Mismatch Severity

**{mismatch_label}**

### Mismatch Score

**{mismatch_score}**

### Constraint Scores

{constraint_scores}

### Prototype Characteristics

This system is:

- rule-based
- transparent
- non-black-box
- non-predictive
- exploratory
- policy-oriented

### Important Note

This prototype does not predict real-world outcomes.

It operationalizes structured heuristics and
constraint interactions to explore plausible humane
slaughter transition barriers and intervention pathways.
""")
