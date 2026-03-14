# LeadGen — Modern Inflection LLC

Local business lead generation and outreach system for custom fridge magnet sales.

Discovers local service businesses via Google Places API, scores them on fit, and generates personalized cold emails, phone scripts, walk-in talking points, and a 3-email follow-up sequence.

## Setup

```bash
pip install -r requirements.txt
export GOOGLE_PLACES_API_KEY="your-api-key-here"
```

Your Google Cloud project needs these APIs enabled:
- Places API
- Geocoding API

## Usage

```bash
# Search all default categories near a ZIP code
python -m leadgen 32765

# Search specific categories
python -m leadgen "Oviedo, FL" --categories "HVAC,plumbing,pest control"

# Save to file
python -m leadgen 32765 -o leads.md

# JSON output (for CRM import or further processing)
python -m leadgen 32765 --json -o leads.json
```

## Output

- **Score 7–10**: Full outreach package (cold email, phone script, walk-in points, 3-email follow-up)
- **Score 4–6**: Discovery and qualification data only
- **Score 1–3**: Excluded from output

## Configuration

Edit `leadgen/config.py` to customize:
- `OWNER_FIRST_NAME` — your name for email sign-offs
- `OWNER_PHONE` — your direct line for the breakup email
- `DEFAULT_CATEGORIES` — which business types to search
- `EXCLUDED_CHAINS` — franchise names to filter out
- `GOOGLE_PLACES_SEARCH_RADIUS_METERS` — search radius (default ~10 miles)

## Project Structure

```
leadgen/
  __init__.py       # Package init
  __main__.py       # python -m entry point
  cli.py            # Argument parsing and main flow
  config.py         # All constants and settings
  discovery.py      # Google Places API search + chain filtering
  qualification.py  # Lead scoring (1–10)
  outreach.py       # Email, phone, walk-in, and follow-up generation
  formatter.py      # Structured text output
```
