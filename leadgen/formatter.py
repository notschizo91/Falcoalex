"""
Output formatter — renders qualified leads and outreach into structured text.
"""

from .discovery import Lead
from .outreach import (
    generate_cold_email,
    generate_phone_script,
    generate_walkin_points,
    generate_followup_sequence,
)
from .config import OUTREACH_SCORE_THRESHOLD, INCLUDE_SCORE_THRESHOLD


def format_lead_full(lead: Lead) -> str:
    """Format a lead with full outreach (score >= OUTREACH_SCORE_THRESHOLD)."""
    email = generate_cold_email(lead)
    script = generate_phone_script(lead)
    walkin = generate_walkin_points(lead)
    followup = generate_followup_sequence(lead)

    contact_parts = []
    if lead.phone:
        contact_parts.append(lead.phone)
    if lead.address:
        contact_parts.append(lead.address)
    if lead.website:
        contact_parts.append(lead.website)
    contact_str = " | ".join(contact_parts)

    walkin_str = "\n".join(f"- {point}" for point in walkin)

    return f"""### LEAD: {lead.business_name}
**Score:** {lead.qualification_score}/10
**Reasoning:** {lead.reasoning}
**Hook:** {lead.suggested_hook}
**Contact:** {contact_str}

**Cold Email:**
Subject: {email['subject']}
{email['body']}

**Phone Script:**
{script}

**Walk-In Points:**
{walkin_str}

**Follow-Up Sequence:**
Day 3:
{followup['day_3']}

Day 7:
{followup['day_7']}

Day 14:
{followup['day_14']}

---
"""


def format_lead_summary(lead: Lead) -> str:
    """Format a lead with discovery + qualification only (score 4–6)."""
    contact_parts = []
    if lead.phone:
        contact_parts.append(lead.phone)
    if lead.address:
        contact_parts.append(lead.address)
    if lead.website:
        contact_parts.append(lead.website)
    contact_str = " | ".join(contact_parts)

    return f"""### LEAD: {lead.business_name}
**Score:** {lead.qualification_score}/10
**Type:** {lead.business_type}
**Reasoning:** {lead.reasoning}
**Contact:** {contact_str}
**Rating:** {lead.google_rating or 'N/A'} ({lead.review_count or 0} reviews)

---
"""


def format_all_leads(leads: list[Lead]) -> str:
    """
    Format all qualified leads into the final output.
    - Score 7+: full outreach
    - Score 4–6: summary only
    - Score 1–3: excluded
    """
    sections = []

    top_leads = [l for l in leads if l.qualification_score >= OUTREACH_SCORE_THRESHOLD]
    mid_leads = [
        l for l in leads
        if INCLUDE_SCORE_THRESHOLD <= l.qualification_score < OUTREACH_SCORE_THRESHOLD
    ]

    if top_leads:
        sections.append(f"# TOP LEADS — Full Outreach ({len(top_leads)} businesses)\n")
        for lead in top_leads:
            sections.append(format_lead_full(lead))

    if mid_leads:
        sections.append(
            f"\n# SECONDARY LEADS — Discovery Only ({len(mid_leads)} businesses)\n"
        )
        for lead in mid_leads:
            sections.append(format_lead_summary(lead))

    excluded_count = len(leads) - len(top_leads) - len(mid_leads)
    if excluded_count > 0:
        sections.append(
            f"\n*{excluded_count} leads scored below {INCLUDE_SCORE_THRESHOLD} and were excluded.*\n"
        )

    if not sections:
        return "No qualifying leads found for this location and category set.\n"

    return "\n".join(sections)
