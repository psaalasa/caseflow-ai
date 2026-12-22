
import json
import math
import os
from urllib.parse import quote

import requests
import streamlit as st


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

API_URL = os.getenv(
    "CASEFLOW_API_URL",
    "http://127.0.0.1:8000",
).rstrip("/")

REQUEST_TIMEOUT = 180

EXAMPLE_TICKETS = [
    "TKT-3002",
    "TKT-3005",
]


st.set_page_config(
    page_title="Caseflow AI | Investigation Workspace",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# Styling
# ---------------------------------------------------------

st.markdown(
    """
    <style>
        .stApp {
            background-color: #0b1120;
            color: #e5e7eb;
        }

        [data-testid="stSidebar"] {
            background-color: #111827;
            border-right: 1px solid #263244;
        }

        [data-testid="stMetric"] {
            background-color: #151f30;
            border: 1px solid #29374b;
            padding: 18px;
            border-radius: 10px;
        }

        [data-testid="stMetricLabel"] {
            color: #9ca3af;
        }

        [data-testid="stMetricValue"] {
            color: #f9fafb;
        }

        .main-header {
            font-size: 30px;
            font-weight: 700;
            color: #f9fafb;
            margin-bottom: 4px;
        }

        .sub-header {
            color: #9ca3af;
            font-size: 14px;
            margin-bottom: 28px;
        }

        .section-heading {
            font-size: 19px;
            font-weight: 600;
            color: #f9fafb;
            margin-top: 22px;
            margin-bottom: 12px;
        }

        .info-card {
            background-color: #151f30;
            border: 1px solid #29374b;
            border-radius: 10px;
            padding: 18px;
            margin-bottom: 12px;
        }

        div.stButton > button[kind="primary"] {
            background-color: #2563eb;
            border: none;
            color: white;
            font-weight: 600;
            min-height: 44px;
        }

        div.stButton > button[kind="primary"]:hover {
            background-color: #1d4ed8;
        }

        hr {
            border-color: #29374b;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def display_value(value):
    """Convert optional values into readable display text."""

    if value is None or value == "":
        return "Not available"

    if isinstance(value, bool):
        return "Yes" if value else "No"

    if isinstance(value, (dict, list)):
        return json.dumps(value, indent=2)

    return str(value)


def format_currency(value):
    """Format valid GBP amounts without inventing missing values."""

    if value is None:
        return "N/A"

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return "N/A"

    if not math.isfinite(value):
        return "N/A"

    return f"£{value:,.2f}"


def readable_label(value):
    """Convert enum values into readable labels."""

    if value is None:
        return "Not available"

    return str(value).replace("_", " ").title()


def validate_investigation_payload(payload):
    """
    Validate the structure of an investigation response.

    Returns an error message if the response is malformed.
    Returns None when the response has the expected structure.
    """

    if not isinstance(payload, dict):
        return "The API returned an invalid response format."

    required_string_fields = [
        "ticket_id",
        "issue_category",
        "status",
        "priority",
        "summary",
        "recommendation",
    ]

    for field in required_string_fields:
        if not isinstance(payload.get(field), str):
            return (
                f"The API response is missing a valid "
                f"'{field}' field."
            )

    if not isinstance(payload.get("requires_human_approval"), bool):
        return (
            "The API response contains an invalid "
            "'requires_human_approval' value."
        )

    if not isinstance(payload.get("evidence"), list):
        return "The API response contains an invalid evidence list."

    if not isinstance(payload.get("missing_information"), list):
        return (
            "The API response contains an invalid "
            "missing_information list."
        )

    for item in payload["evidence"]:
        if not isinstance(item, dict):
            return "The API returned an invalid evidence item."

    for item in payload["missing_information"]:
        if not isinstance(item, str):
            return "The API returned invalid missing-information data."

    evaluation = payload.get("policy_evaluation")

    if evaluation is not None and not isinstance(evaluation, dict):
        return "The API returned an invalid policy evaluation."

    if isinstance(evaluation, dict):

        list_fields = [
            "checks",
            "duplicate_transaction_ids",
            "refundable_transaction_ids",
            "missing_information",
        ]

        for field in list_fields:
            value = evaluation.get(field, [])

            if not isinstance(value, list):
                return (
                    f"The policy evaluation contains an invalid "
                    f"'{field}' field."
                )

        for check in evaluation.get("checks", []):

            if not isinstance(check, dict):
                return "The API returned an invalid policy check."

            if not isinstance(check.get("rule_id"), str):
                return "A policy check has an invalid rule ID."

            if not isinstance(check.get("status"), str):
                return "A policy check has an invalid status."

            if not isinstance(check.get("details"), str):
                return "A policy check has invalid details."

            if not isinstance(check.get("evidence_sources", []), list):
                return "A policy check has invalid evidence sources."

    return None


def group_policy_checks(checks):
    """Group individual policy checks by rule ID, preserving order."""

    grouped_checks = {}

    for check in checks:
        rule_id = check.get("rule_id", "Unknown rule")

        grouped_checks.setdefault(
            rule_id,
            [],
        ).append(check)

    return grouped_checks


def render_policy_checks(checks):
    """Display grouped policy checks without losing individual results."""

    if not checks:
        st.info("No individual policy checks were returned.")
        return

    grouped_checks = group_policy_checks(checks)

    eligibility_rules = {
        "SUB-04.3",
        "SUB-04.4",
        "SUB-04.5",
    }

    for rule_id, rule_checks in grouped_checks.items():

        statuses = [
            str(check.get("status", "unknown")).lower()
            for check in rule_checks
        ]

        status_counts = {}

        for status in statuses:
            status_counts[status] = (
                status_counts.get(status, 0) + 1
            )

        status_summary = ", ".join(
            f"{count} {readable_label(status)}"
            for status, count in status_counts.items()
        )

        check_word = "check" if len(rule_checks) == 1 else "checks"

        needs_attention = any(
            status in ["fail", "unknown"]
            for status in statuses
        )

        with st.expander(
            f"{rule_id} — {len(rule_checks)} {check_word} · {status_summary}",
            expanded=needs_attention,
        ):

            for index, check in enumerate(rule_checks, start=1):

                status = str(
                    check.get("status", "unknown")
                ).lower()

                st.markdown(
                    f"**Check {index} — {readable_label(status)}**"
                )

                if status == "pass":
                    st.success("Policy check passed")

                elif status == "fail":

                    if rule_id in eligibility_rules:
                        st.error("Refund eligibility condition failed")
                    else:
                        st.error("Policy check failed")

                elif status == "unknown":
                    st.warning("Unable to determine")

                else:
                    st.info(readable_label(status))

                st.text(
                    check.get(
                        "details",
                        "No additional details.",
                    )
                )

                sources = check.get("evidence_sources", [])

                if sources:

                    st.caption("Supporting evidence sources")

                    for source in sources:
                        st.code(str(source), language=None)

                if index < len(rule_checks):
                    st.divider()


def render_evidence_group(title, items, empty_message):
    """Render a collection of supporting evidence."""

    st.markdown(f"#### {title}")

    if not items:
        st.caption(empty_message)
        return

    for index, item in enumerate(items, start=1):

        with st.container(border=True):

            st.markdown(f"**Evidence {index}**")

            st.text(
                item.get(
                    "description",
                    "No description available.",
                )
            )

            st.caption(
                f"Source: {display_value(item.get('source'))}"
            )

            policy_reference = item.get("policy_reference")

            if policy_reference:
                st.caption(
                    f"Policy reference: {policy_reference}"
                )


def check_api_health():
    """Check whether the FastAPI backend is reachable."""

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5,
        )

        if response.status_code != 200:
            return False

        payload = response.json()

        return (
            isinstance(payload, dict)
            and payload.get("status") == "healthy"
        )

    except (
        requests.RequestException,
        ValueError,
        TypeError,
    ):
        return False


def investigate_ticket(ticket_id):
    """
    Send an investigation request to the FastAPI backend.

    Returns:
        (result, None) on success.
        (None, error_message) on failure.
    """

    encoded_ticket_id = quote(ticket_id, safe="")

    try:
        response = requests.post(
            f"{API_URL}/investigate/{encoded_ticket_id}",
            timeout=REQUEST_TIMEOUT,
        )

        if response.status_code != 200:

            try:
                error_payload = response.json()

                if isinstance(error_payload, dict):
                    detail = error_payload.get(
                        "detail",
                        response.text,
                    )
                else:
                    detail = response.text

            except ValueError:
                detail = response.text

            return None, (
                f"API returned HTTP {response.status_code}: "
                f"{str(detail)[:1000]}"
            )

        try:
            payload = response.json()

        except ValueError:
            return None, (
                "The API returned an invalid JSON response. "
                "Check the backend logs."
            )

        validation_error = validate_investigation_payload(payload)

        if validation_error:
            return None, validation_error

        if payload["ticket_id"] != ticket_id:
            return None, (
                "The API returned a result for a different ticket. "
                "The investigation has been rejected."
            )

        return payload, None

    except requests.Timeout:
        return None, (
            "The investigation timed out. "
            "The backend may still be processing the request."
        )

    except requests.ConnectionError:
        return None, (
            "Could not connect to the API. "
            "Check that the FastAPI server is running."
        )

    except requests.RequestException as exc:
        return None, f"Request failed: {exc}"


# ---------------------------------------------------------
# Session state
# ---------------------------------------------------------

if "investigation_result" not in st.session_state:
    st.session_state.investigation_result = None

if "investigation_error" not in st.session_state:
    st.session_state.investigation_error = None


# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------

with st.sidebar:

    st.markdown("## CASEFLOW AI")
    st.caption("Payments investigation workspace")

    st.divider()

    st.markdown("### System status")

    if check_api_health():
        st.success("API connected")
    else:
        st.error("API unavailable")

    st.caption(f"Backend: {API_URL}")

    st.divider()

    st.markdown("### Investigation")

    selected_ticket = st.selectbox(
        "Example tickets",
        EXAMPLE_TICKETS,
    )

    st.caption(
        "Select an example ticket or enter another ticket ID "
        "in the main workspace."
    )

    st.divider()

    st.caption(
        "Caseflow AI provides AI-assisted investigations "
        "with deterministic policy evaluation and human oversight."
    )


# ---------------------------------------------------------
# Main header
# ---------------------------------------------------------

st.markdown(
    '<div class="main-header">Investigation Workspace</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="sub-header">'
    'Review customer cases, evaluate policy eligibility, '
    'and inspect supporting evidence.'
    '</div>',
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Ticket input
# ---------------------------------------------------------

st.markdown("### Start an investigation")

col_input, col_button = st.columns([4, 1])

with col_input:

    ticket_id = st.text_input(
        "Ticket ID",
        value=selected_ticket,
        placeholder="e.g. TKT-3002",
        label_visibility="collapsed",
        max_chars=100,
    ).strip()

with col_button:

    investigate_clicked = st.button(
        "Investigate",
        type="primary",
        use_container_width=True,
    )


if investigate_clicked:

    if not ticket_id:

        st.session_state.investigation_result = None
        st.session_state.investigation_error = None

        st.warning("Enter a ticket ID before investigating.")

    else:

        # Clear the previous result so it cannot be mistaken
        # for the result of the new investigation.
        st.session_state.investigation_result = None
        st.session_state.investigation_error = None

        with st.spinner(
            f"Investigating {ticket_id}. This may take a moment..."
        ):

            result, error = investigate_ticket(ticket_id)

        if error:
            st.session_state.investigation_error = error

        else:
            st.session_state.investigation_result = result


# ---------------------------------------------------------
# Display investigation error
# ---------------------------------------------------------

if st.session_state.investigation_error:
    st.error(st.session_state.investigation_error)


# ---------------------------------------------------------
# Display investigation
# ---------------------------------------------------------

result = st.session_state.investigation_result


if result:

    evaluation = result.get("policy_evaluation") or {}

    st.divider()

    # -----------------------------------------------------
    # Case overview
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">Case overview</div>',
        unsafe_allow_html=True,
    )

    overview_col1, overview_col2, overview_col3 = st.columns(3)

    with overview_col1:
        st.metric(
            "Ticket ID",
            display_value(result.get("ticket_id")),
        )

    with overview_col2:
        st.metric(
            "Priority",
            display_value(result.get("priority")),
        )

    with overview_col3:
        st.metric(
            "Investigation status",
            readable_label(result.get("status")),
        )

    st.markdown(
        f"**Issue category:** "
        f"{readable_label(result.get('issue_category'))}"
    )

    st.markdown("#### Investigation summary")

    with st.container(border=True):
        st.text(result.get("summary", "No summary available."))

    # -----------------------------------------------------
    # Policy evaluation
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">Policy evaluation</div>',
        unsafe_allow_html=True,
    )

    decision = evaluation.get("decision")
    approval_eligible = evaluation.get("approval_eligible")

    if decision == "eligible_for_human_approval":

        st.success(
            "Eligible for human approval — "
            "this is not an automatic refund."
        )

    elif decision == "not_eligible":

        st.error(
            "Not eligible for refund under the evaluated policy."
        )

    elif decision == "awaiting_evidence":

        st.warning(
            "Additional evidence is required before a decision."
        )

    elif decision == "escalated":

        st.warning(
            "This case requires escalation."
        )

    elif decision == "not_applicable":

        st.info(
            "No applicable policy decision was made."
        )

    else:

        st.info(
            f"Decision: {readable_label(decision)}"
        )

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            "Case value",
            format_currency(
                evaluation.get("case_value_gbp")
            ),
        )

    with metric2:
        st.metric(
            "Proposed refund",
            format_currency(
                evaluation.get("proposed_refund_amount_gbp")
            ),
        )

    with metric3:
        st.metric(
            "Previous approved refunds",
            format_currency(
                evaluation.get("previous_approved_refunds_gbp")
            ),
        )

    detail1, detail2 = st.columns(2)

    with detail1:

        st.markdown("**Required approver**")

        st.write(
            display_value(
                evaluation.get("required_approver")
            )
        )

        st.markdown("**Approval value**")

        st.write(
            format_currency(
                evaluation.get("approval_value_gbp")
            )
        )

    with detail2:

        st.markdown("**Human review required**")

        st.write(
            "Yes" if result.get("requires_human_approval") else "No"
        )

        st.markdown("**Refund eligibility**")

        if approval_eligible is True:
            st.write("Eligible for human approval")

        elif approval_eligible is False:
            st.write("Not eligible for a refund")

        else:
            st.write("Not available")

        st.caption(
            "Human review may still be required to communicate the "
            "outcome or complete the case. Refund eligibility does "
            "not mean a refund has been approved."
        )

    # -----------------------------------------------------
    # Transaction references
    # -----------------------------------------------------

    st.markdown("#### Transaction references")

    transaction_col1, transaction_col2 = st.columns(2)

    with transaction_col1:

        st.markdown("**Duplicate transactions**")

        duplicate_ids = evaluation.get(
            "duplicate_transaction_ids",
            [],
        )

        if duplicate_ids:

            for transaction_id in duplicate_ids:
                st.code(str(transaction_id), language=None)

        else:

            st.caption("No duplicate transactions identified.")

    with transaction_col2:

        st.markdown("**Refundable transactions**")

        refundable_ids = evaluation.get(
            "refundable_transaction_ids",
            [],
        )

        if refundable_ids:

            for transaction_id in refundable_ids:
                st.code(str(transaction_id), language=None)

        else:

            st.caption("No refundable transactions identified.")

    # -----------------------------------------------------
    # Policy checks
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">Policy checks</div>',
        unsafe_allow_html=True,
    )

    render_policy_checks(
        evaluation.get("checks", [])
    )

    # -----------------------------------------------------
    # Evidence — separated by evidence type
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">Supporting evidence</div>',
        unsafe_allow_html=True,
    )

    evidence_items = result.get("evidence", [])

    case_evidence = [
        item
        for item in evidence_items
        if not item.get("policy_reference")
    ]

    policy_evidence = [
        item
        for item in evidence_items
        if item.get("policy_reference")
    ]

    render_evidence_group(
        "Case evidence",
        case_evidence,
        "No case-specific evidence was returned.",
    )

    render_evidence_group(
        "Policy references",
        policy_evidence,
        "No supporting policy references were returned.",
    )

    # -----------------------------------------------------
    # Missing information
    # -----------------------------------------------------

    missing_information = (
        result.get("missing_information", [])
        + evaluation.get("missing_information", [])
    )

    # Remove duplicates while preserving their original order.
    missing_information = list(
        dict.fromkeys(missing_information)
    )

    st.markdown(
        '<div class="section-heading">Outstanding information</div>',
        unsafe_allow_html=True,
    )

    if missing_information:

        for item in missing_information:
            st.warning(item)

    else:

        st.success("No outstanding information was reported.")

    # -----------------------------------------------------
    # Recommendation
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">Recommended action</div>',
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        st.text(
            result.get(
                "recommendation",
                "No recommendation available.",
            )
        )

    # -----------------------------------------------------
    # Human oversight notice
    # -----------------------------------------------------

    st.divider()

    st.info(
        "**Human oversight:** Caseflow AI assists with "
        "investigation and policy evaluation. It does not "
        "automatically issue refunds or replace an authorised "
        "human decision-maker."
    )

    # -----------------------------------------------------
    # Export investigation
    # -----------------------------------------------------

    st.download_button(
        label="Download investigation report (JSON)",
        data=json.dumps(
            result,
            indent=4,
            ensure_ascii=False,
        ),
        file_name=(
            f"{result.get('ticket_id', 'case')}_investigation.json"
        ),
        mime="application/json",
    )


else:

    st.divider()

    st.markdown("### Ready for investigation")

    st.write(
        "Enter a ticket ID and select **Investigate** to begin. "
        "Caseflow AI will retrieve relevant policy information, "
        "evaluate the case, and return an evidence-backed recommendation."
    )

    st.markdown("#### What this workspace provides")

    feature1, feature2, feature3 = st.columns(3)

    with feature1:

        st.markdown("**Policy evaluation**")

        st.caption(
            "Deterministic checks against applicable business rules."
        )

    with feature2:

        st.markdown("**Evidence traceability**")

        st.caption(
            "Supporting evidence and policy references for each case."
        )

    with feature3:

        st.markdown("**Human oversight**")

        st.caption(
            "Recommendations remain subject to authorised human review."
        )
