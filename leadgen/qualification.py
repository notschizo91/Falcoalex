"""
Step 2: Qualification — Score each lead 1–10 based on fit for fridge magnet sales.
"""

from .discovery import Lead
from .config import EXCLUDED_CHAINS

# Business types that strongly benefit from fridge magnets (repeat/referral-heavy)
HIGH_VALUE_TYPES = {
    "hvac", "plumbing", "pest control", "pool service",
    "appliance repair", "electrical", "locksmith",
    "garage door repair", "cleaning services",
}

# Types that are moderately good fits
MEDIUM_VALUE_TYPES = {
    "roofing", "landscaping", "auto mechanic",
}


def _has_promo_indicators(website: str) -> bool:
    """
    Heuristic: check if website URL suggests existing promo/merch programs.
    A proper implementation would fetch and parse the page; this is a placeholder
    that returns False so it doesn't penalize without evidence.
    """
    return False


def qualify_lead(lead: Lead) -> Lead:
    """
    Score a lead 1–10 and populate reasoning + suggested_hook.
    Mutates and returns the same Lead object.
    """
    score = 5  # baseline

    btype = lead.business_type.lower()

    # Business type fit
    if any(t in btype for t in HIGH_VALUE_TYPES):
        score += 2
    elif any(t in btype for t in MEDIUM_VALUE_TYPES):
        score += 1

    # Google rating and reviews
    if lead.google_rating and lead.google_rating >= 4.0:
        score += 1
    if lead.review_count and lead.review_count >= 50:
        score += 1
    elif lead.review_count and lead.review_count < 20:
        score -= 1

    # Web presence
    if lead.website:
        if _has_promo_indicators(lead.website):
            score -= 1  # already doing promos
    else:
        score -= 1  # no website = unlikely to value marketing

    # Chain double-check (should already be filtered, but defensive)
    if any(chain in lead.business_name.lower() for chain in EXCLUDED_CHAINS):
        score -= 3

    # Clamp
    score = max(1, min(10, score))

    lead.qualification_score = score
    lead.reasoning = _generate_reasoning(lead, score)
    lead.suggested_hook = _generate_hook(lead)

    return lead


def _generate_reasoning(lead: Lead, score: int) -> str:
    """One-sentence explanation of the score."""
    parts = []
    btype = lead.business_type.lower()

    if any(t in btype for t in HIGH_VALUE_TYPES):
        parts.append(f"{lead.business_type} businesses rely heavily on repeat customers")
    elif any(t in btype for t in MEDIUM_VALUE_TYPES):
        parts.append(f"{lead.business_type} has moderate repeat-customer potential")

    if lead.google_rating and lead.google_rating >= 4.0 and lead.review_count and lead.review_count >= 50:
        parts.append(f"strong reputation ({lead.google_rating} stars, {lead.review_count} reviews)")
    elif lead.review_count and lead.review_count < 20:
        parts.append("limited online presence")

    if lead.website:
        parts.append("has website")
    else:
        parts.append("no website found")

    return "; ".join(parts) + "." if parts else "Standard local service business."


def _generate_hook(lead: Lead) -> str:
    """One-sentence personalized pitch angle."""
    btype = lead.business_type.lower()
    name = lead.business_name

    hooks = {
        "hvac": (
            f"{name}'s customers will need service again in 12–18 months — "
            "a fridge magnet ensures they call you back instead of Googling a competitor."
        ),
        "plumbing": (
            f"When a pipe bursts at 2 AM, {name}'s number on the fridge "
            "is the difference between getting the call and losing it to a search ad."
        ),
        "pest control": (
            f"{name} runs on quarterly renewals — a magnet on every customer's "
            "fridge is a constant reminder to rebook instead of shopping around."
        ),
        "pool service": (
            f"Pool season comes every year; a {name} magnet on the fridge means "
            "your customers call you first when it's time to open or close."
        ),
        "electrical": (
            f"Homeowners rarely plan electrical work in advance — "
            f"when they need it, {name}'s magnet on the fridge gets the call."
        ),
        "appliance repair": (
            f"Appliances break without warning; a {name} magnet on the fridge "
            "puts your number right where the problem happens."
        ),
        "locksmith": (
            f"Lockouts are emergencies — a {name} magnet on the fridge means "
            "your customer doesn't have to panic-Google a stranger."
        ),
        "garage door repair": (
            f"Garage door issues are urgent — {name}'s number on the fridge "
            "beats a frantic Google search every time."
        ),
        "cleaning services": (
            f"{name}'s clients rebook regularly — a magnet on their fridge "
            "keeps your number top of mind between cleanings."
        ),
        "roofing": (
            f"Roof problems are stressful; when {name}'s past customers "
            "see a leak, your magnet on their fridge makes you the first call."
        ),
        "landscaping": (
            f"Seasonal landscaping means {name}'s customers need you "
            "multiple times a year — a fridge magnet keeps your name in rotation."
        ),
        "auto mechanic": (
            f"Car trouble is unexpected — a {name} magnet on the fridge means "
            "your customers don't default to the nearest chain shop."
        ),
    }

    for key, hook in hooks.items():
        if key in btype:
            return hook

    return (
        f"A {name} magnet on every customer's fridge turns a one-time job "
        "into a lifetime of repeat calls."
    )


def qualify_leads(leads: list[Lead]) -> list[Lead]:
    """Score all leads and return sorted by qualification_score descending."""
    qualified = [qualify_lead(lead) for lead in leads]
    qualified.sort(key=lambda x: x.qualification_score, reverse=True)
    return qualified
