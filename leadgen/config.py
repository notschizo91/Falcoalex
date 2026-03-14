"""Configuration constants for the lead generation system."""

# Company info
COMPANY_NAME = "Modern Inflection LLC"
COMPANY_LOCATION = "Oviedo, Florida"
PRICE_PER_UNIT = 1.00
MIN_ORDER = 250
OWNER_FIRST_NAME = "Alex"  # Used in email sign-offs
OWNER_PHONE = "[YOUR PHONE]"  # Replace with actual phone

# Default target business categories
DEFAULT_CATEGORIES = [
    "HVAC",
    "plumbing",
    "electrical",
    "auto mechanic",
    "roofing",
    "pest control",
    "landscaping",
    "pool service",
    "appliance repair",
    "locksmith",
    "garage door repair",
    "cleaning services",
]

# Known national chains/franchises to exclude
EXCLUDED_CHAINS = [
    "roto-rooter",
    "mr. rooter",
    "one hour heating",
    "benjamin franklin plumbing",
    "mister sparky",
    "merry maids",
    "servpro",
    "servicemaster",
    "stanley steemer",
    "orkin",
    "terminix",
    "truly nolen",
    "jiffy lube",
    "meineke",
    "midas",
    "pep boys",
    "firestone",
    "goodyear",
    "aamco",
    "maaco",
    "home depot",
    "lowe's",
    "ace hardware",
    "sears",
    "mr. electric",
    "aire serv",
    "rainbow international",
    "molly maid",
    "mosquito joe",
    "mosquito authority",
    "aptive environmental",
    "abc home & commercial",
    "poolwerx",
    "pool scouts",
    "aspen air",
    "pop-a-lock",
    "the flying locksmiths",
    "precision door",
    "overhead door",
]

# Qualification thresholds
OUTREACH_SCORE_THRESHOLD = 7  # Generate full outreach for scores >= this
INCLUDE_SCORE_THRESHOLD = 4   # Include in output for scores >= this

# Follow-up schedule (days after initial outreach)
FOLLOWUP_DAY_1 = 3   # "The Bump"
FOLLOWUP_DAY_2 = 7   # "The Value Add"
FOLLOWUP_DAY_3 = 14  # "The Breakup"

# Google Places API config
GOOGLE_PLACES_SEARCH_RADIUS_METERS = 16093  # ~10 miles
GOOGLE_PLACES_MAX_RESULTS_PER_CATEGORY = 20
