import json

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="DPQI Partnership Network",
    page_icon=":material/hub:",
    layout="wide",
)


PARTNER_GROUPS = {
    "DPQI": "#1f5f8b",
    "Branch": "#5b8e7d",
    "Public Health": "#c45f3c",
    "Health Care": "#7868a6",
    "Community": "#b6872d",
    "Data & Research": "#4f7f9f",
}


NODES = [
    {
        "id": "dpqi",
        "label": "Division of Prevention and Quality Improvement",
        "group": "DPQI",
        "value": 34,
        "title": "Backbone division for chronic disease prevention and health care access.",
    },
    {
        "id": "chronic_disease",
        "label": "Chronic Disease Prevention Branch",
        "group": "Branch",
        "value": 22,
        "title": "Programs focused on prevention, risk reduction, and long-term health outcomes.",
    },
    {
        "id": "health_access",
        "label": "Health Care Access Branch",
        "group": "Branch",
        "value": 22,
        "title": "Programs focused on access to care for underserved Kentuckians.",
    },
    {
        "id": "local_health",
        "label": "Local Health Departments",
        "group": "Public Health",
        "value": 18,
        "title": "County and district partners for local implementation and referral pathways.",
    },
    {
        "id": "community_orgs",
        "label": "Community-Based Organizations",
        "group": "Community",
        "value": 17,
        "title": "Local organizations supporting outreach, navigation, and trusted engagement.",
    },
    {
        "id": "clinics",
        "label": "Primary Care & Safety Net Clinics",
        "group": "Health Care",
        "value": 17,
        "title": "Clinical partners for screening, referral, treatment, and follow-up.",
    },
    {
        "id": "fqhc",
        "label": "FQHCs & Rural Clinics",
        "group": "Health Care",
        "value": 15,
        "title": "Access points for medically underserved and rural communities.",
    },
    {
        "id": "hospitals",
        "label": "Hospitals & Health Systems",
        "group": "Health Care",
        "value": 15,
        "title": "Care coordination, quality improvement, reporting, and community benefit partners.",
    },
    {
        "id": "universities",
        "label": "Universities & Evaluation Partners",
        "group": "Data & Research",
        "value": 14,
        "title": "Research, discovery, evaluation, and translation support.",
    },
    {
        "id": "data_systems",
        "label": "Data & Surveillance Systems",
        "group": "Data & Research",
        "value": 14,
        "title": "Shared measurement, performance monitoring, and public health decision support.",
    },
    {
        "id": "palliative",
        "label": "Palliative Care Education Program",
        "group": "Health Care",
        "value": 13,
        "title": "Consumer and professional education aligned with quality improvement.",
    },
    {
        "id": "coalitions",
        "label": "Statewide Coalitions",
        "group": "Community",
        "value": 13,
        "title": "Cross-sector partners aligning prevention priorities and implementation.",
    },
    {
        "id": "payers",
        "label": "Payers & Managed Care",
        "group": "Health Care",
        "value": 12,
        "title": "Coverage, referral, and incentive alignment partners.",
    },
    {
        "id": "policy",
        "label": "Policy & Funding Partners",
        "group": "Public Health",
        "value": 12,
        "title": "Partners supporting sustainability, grant alignment, and systems change.",
    },
]


EDGES = [
    ("dpqi", "chronic_disease", "Program leadership", 5),
    ("dpqi", "health_access", "Program leadership", 5),
    ("dpqi", "palliative", "Program coordination", 3),
    ("chronic_disease", "local_health", "Prevention implementation", 4),
    ("chronic_disease", "community_orgs", "Outreach and education", 3),
    ("chronic_disease", "coalitions", "Shared priorities", 4),
    ("chronic_disease", "universities", "Translation and evaluation", 3),
    ("chronic_disease", "data_systems", "Shared measurement", 3),
    ("health_access", "clinics", "Access to care", 4),
    ("health_access", "fqhc", "Underserved populations", 4),
    ("health_access", "hospitals", "Quality improvement", 3),
    ("health_access", "payers", "Coverage alignment", 2),
    ("health_access", "policy", "Sustainability", 2),
    ("local_health", "community_orgs", "Local referral pathways", 3),
    ("clinics", "fqhc", "Care coordination", 2),
    ("clinics", "data_systems", "Reporting and follow-up", 2),
    ("hospitals", "data_systems", "Quality reporting", 2),
    ("coalitions", "policy", "Systems change", 2),
    ("universities", "data_systems", "Evaluation", 2),
    ("community_orgs", "payers", "Navigation support", 1),
]


def build_network_html(selected_groups: list[str], show_labels: bool) -> str:
    visible_nodes = [node for node in NODES if node["group"] in selected_groups]
    visible_ids = {node["id"] for node in visible_nodes}
    nodes = [
        {
            **node,
            "color": {
                "background": PARTNER_GROUPS[node["group"]],
                "border": "#17324d",
                "highlight": {"background": "#f3b340", "border": "#17324d"},
            },
            "font": {"color": "#14213d", "size": 15, "face": "Inter"},
            "shape": "dot",
        }
        for node in visible_nodes
    ]
    edges = [
        {
            "from": source,
            "to": target,
            "title": label,
            "value": weight,
            "color": {"color": "#7b8794", "highlight": "#17324d"},
            "smooth": {"type": "continuous"},
        }
        for source, target, label, weight in EDGES
        if source in visible_ids and target in visible_ids
    ]

    return f"""
    <!doctype html>
    <html>
      <head>
        <script src="https://unpkg.com/vis-network@9.1.9/standalone/umd/vis-network.min.js"></script>
        <style>
          html, body {{
            margin: 0;
            padding: 0;
            background: #f7f9fb;
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
          }}
          #network {{
            width: 100%;
            height: 640px;
            border: 1px solid #d8dee6;
            border-radius: 8px;
            background: #ffffff;
          }}
        </style>
      </head>
      <body>
        <div id="network"></div>
        <script>
          const nodes = new vis.DataSet({json.dumps(nodes)});
          const edges = new vis.DataSet({json.dumps(edges)});
          const container = document.getElementById("network");
          const data = {{ nodes, edges }};
          const options = {{
            interaction: {{
              hover: true,
              tooltipDelay: 120,
              navigationButtons: true,
              keyboard: true
            }},
            nodes: {{
              borderWidth: 2,
              scaling: {{ min: 14, max: 38 }},
              font: {{ vadjust: 28, multi: true, size: {15 if show_labels else 0} }}
            }},
            edges: {{
              width: 1.4,
              scaling: {{ min: 1, max: 5 }},
              arrows: {{ to: {{ enabled: false }} }},
              font: {{ align: "middle", size: 11, strokeWidth: 3, strokeColor: "#ffffff" }}
            }},
            physics: {{
              stabilization: {{ iterations: 250 }},
              barnesHut: {{
                gravitationalConstant: -4200,
                centralGravity: 0.22,
                springLength: 150,
                springConstant: 0.04,
                damping: 0.18
              }}
            }}
          }};
          const network = new vis.Network(container, data, options);
          network.once("stabilizationIterationsDone", () => {{
            network.fit({{ animation: {{ duration: 500, easingFunction: "easeInOutQuad" }} }});
          }});
        </script>
      </body>
    </html>
    """


st.title("DPQI Partnership Network")
st.caption("Division of Prevention and Quality Improvement")

st.markdown(
    """
This simple network view reframes the Partnership Network concept around DPQI's work
in chronic disease prevention, health care access, quality improvement, and support for
underserved Kentuckians.
"""
)

with st.sidebar:
    st.header("Network Controls")
    selected_groups = st.multiselect(
        "Partner types",
        options=list(PARTNER_GROUPS),
        default=list(PARTNER_GROUPS),
    )
    show_labels = st.toggle("Show node labels", value=True)

    st.header("Legend")
    for group, color in PARTNER_GROUPS.items():
        st.markdown(
            f"<span style='display:inline-block;width:12px;height:12px;border-radius:50%;"
            f"background:{color};margin-right:8px;'></span>{group}",
            unsafe_allow_html=True,
        )

if not selected_groups:
    st.warning("Select at least one partner type to display the network.")
else:
    components.html(build_network_html(selected_groups, show_labels), height=660)

metric_columns = st.columns(4)
metric_columns[0].metric("Partner nodes", len(NODES))
metric_columns[1].metric("Relationship links", len(EDGES))
metric_columns[2].metric("Program branches", 2)
metric_columns[3].metric("Focus areas", "Prevention + Access")

st.subheader("DPQI Partnership Focus")
st.write(
    "DPQI connects public health programs, clinical partners, community organizations, "
    "data and research partners, and policy or funding partners to move prevention work "
    "from research and discovery into delivery across Kentucky."
)

st.info(
    "Source context: Kentucky CHFS describes DPQI as including the Chronic Disease "
    "Prevention Branch and Health Care Access Branch, with a role in chronic disease "
    "prevention and access for underserved populations."
)
