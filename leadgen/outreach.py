"""
Step 3: Outreach Generation — Cold email, phone script, and walk-in talking points.
Step 4: Follow-Up Sequence — 3-email drip for every lead that gets initial outreach.

All copy is personalized per lead. Tone: one local business owner to another.
"""

from .discovery import Lead
from .config import OWNER_FIRST_NAME, OWNER_PHONE, PRICE_PER_UNIT, MIN_ORDER


# ---------------------------------------------------------------------------
# Step 3A: Cold Email
# ---------------------------------------------------------------------------

def generate_cold_email(lead: Lead) -> dict:
    """Return {"subject": ..., "body": ...} for the initial cold email."""
    name = lead.business_name
    btype = lead.business_type.lower()
    owner = lead.owner_name or ""

    greeting = f"Hi {owner}," if owner else f"Hi,"

    # Pick a pain-point opener based on business type
    pain_points = {
        "hvac": "When a customer's AC dies next summer, will they remember who installed it — or just Google 'HVAC near me'?",
        "plumbing": "When a pipe bursts at midnight, your customer grabs whatever number they can find fastest.",
        "pest control": "Quarterly pest service means 4 times a year your customer decides whether to call you back or try someone new.",
        "pool service": "Every spring your customers decide who opens their pool. The company they remember gets the call.",
        "electrical": "Electrical problems don't come with a warning. When one hits, your customer reaches for whatever number is closest.",
        "appliance repair": "When a fridge or washer dies, the first number a homeowner finds gets the job.",
        "locksmith": "Lockouts are panicked moments. Your customer calls whoever they can find in 10 seconds.",
        "garage door repair": "A stuck garage door at 7 AM is an emergency. The number on the fridge gets the call.",
        "cleaning services": "Between cleanings, it's easy for a busy homeowner to forget who they used last time.",
        "roofing": "Most homeowners need a roofer once every 10–15 years. When that day comes, will they remember you?",
        "landscaping": "Seasonal work means your customers re-decide who to hire every few months.",
        "auto mechanic": "When a check-engine light comes on, your customer calls whoever they remember first.",
    }

    pain = ""
    for key, text in pain_points.items():
        if key in btype:
            pain = text
            break
    if not pain:
        pain = "When your customer needs your service again, will they remember your name — or Google a competitor?"

    subject = f"A dollar to stay on your customer's fridge — {name}"

    body = f"""{greeting}

{pain}

I make custom fridge magnets for local service businesses here in Central Florida. Your logo, your number, stuck on your customer's fridge — seen 15+ times a day. Costs less than a single Google Ads click.

${PRICE_PER_UNIT:.0f} each, {MIN_ORDER} minimum.

Can I send you a free mockup with your logo and number? Takes me 10 minutes.

{OWNER_FIRST_NAME}"""

    return {"subject": subject, "body": body}


# ---------------------------------------------------------------------------
# Step 3B: Phone Script
# ---------------------------------------------------------------------------

def generate_phone_script(lead: Lead) -> str:
    """Return a 30-second phone script."""
    name = lead.business_name
    owner = lead.owner_name

    if owner:
        opening = f"Hi {owner}, this is {OWNER_FIRST_NAME}."
    else:
        opening = f"Hi, this is {OWNER_FIRST_NAME}."

    # Build a compliment from reviews if available
    if lead.google_rating and lead.google_rating >= 4.0 and lead.review_count:
        compliment = (
            f"I saw {name} has a {lead.google_rating}-star rating with "
            f"{lead.review_count} reviews — that's really solid for a local business."
        )
    else:
        compliment = (
            f"I came across {name} and can tell you guys have a great "
            f"reputation in the area."
        )

    script = f"""{opening} {compliment}

I run a small 3D printing shop here in Oviedo and I make custom fridge magnets for local service businesses like yours. Your logo, your number, something your customers stick on their fridge and see every day.

They're a dollar each, minimum 250.

Can I send you a free mockup? Takes me 10 minutes, no obligation at all.

(If they say "we already have magnets": "Happy to hear that — if you ever want to compare quality or pricing, I'll send a sample. No pressure.")"""

    return script


# ---------------------------------------------------------------------------
# Step 3C: Walk-In Talking Points
# ---------------------------------------------------------------------------

def generate_walkin_points(lead: Lead) -> list[str]:
    """Return 3 bullet points for an in-person drop-in."""
    name = lead.business_name
    return [
        (
            'Hand them the sample magnet. Let the product do the talking. '
            f'"This is what I make for local businesses like {name}."'
        ),
        (
            '"A dollar each, your logo, your number. Your customer sticks it '
            'on their fridge and sees your name every single day."'
        ),
        (
            "Leave a sample magnet and a card with a QR code linking to your "
            "proof approval page or direct contact. \"Take a look when you get "
            "a chance — I'll make a free mockup if you're interested.\""
        ),
    ]


# ---------------------------------------------------------------------------
# Step 4: Follow-Up Sequence
# ---------------------------------------------------------------------------

def _business_type_insight(lead: Lead) -> str:
    """Return a one-liner insight specific to the business type for Day 7."""
    btype = lead.business_type.lower()
    insights = {
        "hvac": (
            "Most HVAC customers need service again within 18 months. "
            "The question is whether they remember your name or Google a new company."
        ),
        "plumbing": (
            "Emergency plumbing calls go to whoever the homeowner remembers first. "
            "A magnet on the fridge makes that you."
        ),
        "pest control": (
            "Quarterly pest control means 4 chances a year for your customer "
            "to either call you back or shop around."
        ),
        "pool service": (
            "Pool owners make the 'who do I call' decision at least twice a year. "
            "A magnet tips that decision your way."
        ),
        "electrical": (
            "Nobody plans for electrical problems. When one hits, the number on "
            "the fridge wins over a Google search every time."
        ),
        "appliance repair": (
            "The average home has 8+ major appliances. That's 8 chances for "
            "something to break and for your number to be the one they grab."
        ),
        "locksmith": (
            "A lockout is a 60-second decision. If your number is on the fridge, "
            "you get the call before your customer even thinks to search online."
        ),
        "garage door repair": (
            "Garage door problems block someone's entire morning. They call the "
            "first number they find — make sure that's yours."
        ),
        "cleaning services": (
            "Cleaning clients rebook every 1–4 weeks. A magnet keeps you top "
            "of mind so they don't start comparing prices online."
        ),
        "roofing": (
            "When a roof leaks, homeowners panic. The company they remember — or "
            "see on their fridge — gets called first."
        ),
        "landscaping": (
            "Spring cleanup, summer mowing, fall leaves. Every season is a "
            "chance for your customer to pick someone new — unless your name "
            "is already on their fridge."
        ),
        "auto mechanic": (
            "The average car needs service 2–3 times a year. A magnet is "
            "cheap insurance that those visits happen at your shop."
        ),
    }
    for key, insight in insights.items():
        if key in btype:
            return insight
    return (
        "Your customers will need service again. The question is whether "
        "they remember your name or start searching from scratch."
    )


def generate_followup_sequence(lead: Lead) -> dict:
    """
    Return {"day_3": ..., "day_7": ..., "day_14": ...} follow-up emails.
    All under 75 words, plain text, written like a real person on their phone.
    """
    name = lead.business_name

    day_3 = f"""Hey, just bumping my note from a few days ago. The average homeowner sees their fridge 15+ times a day. That's 15 daily impressions of {name} for less than a penny each.

Happy to send a free mockup with your logo — no obligation, takes me 10 minutes.

{OWNER_FIRST_NAME}"""

    insight = _business_type_insight(lead)
    day_7 = f"""{insight}

I make custom fridge magnets — your logo, your number, a dollar each. Free mockup, no commitment. Just say the word.

{OWNER_FIRST_NAME}"""

    day_14 = f"""I don't want to clog your inbox. If you ever want to put {name}'s brand on your customers' fridges for a dollar each, here's my direct line: {OWNER_PHONE}.

Either way, I appreciate your time.

{OWNER_FIRST_NAME}"""

    return {"day_3": day_3, "day_7": day_7, "day_14": day_14}
