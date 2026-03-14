"""
Step 1: Discovery — Find local service businesses via Google Places API.

Searches by ZIP/city+state and business category, extracts listing data,
and filters out national chains and franchises.
"""

import json
import os
import re
import time
from dataclasses import dataclass, field, asdict
from typing import Optional

import requests

from .config import (
    DEFAULT_CATEGORIES,
    EXCLUDED_CHAINS,
    GOOGLE_PLACES_SEARCH_RADIUS_METERS,
    GOOGLE_PLACES_MAX_RESULTS_PER_CATEGORY,
)


@dataclass
class Lead:
    """A discovered local business lead."""

    business_name: str
    business_type: str
    phone: str = ""
    address: str = ""
    city: str = ""
    state: str = ""
    zip: str = ""
    website: str = ""
    google_rating: Optional[float] = None
    review_count: Optional[int] = None
    owner_name: str = ""
    place_id: str = ""
    # Filled in by qualification step
    qualification_score: int = 0
    reasoning: str = ""
    suggested_hook: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


def _get_api_key() -> str:
    key = os.environ.get("GOOGLE_PLACES_API_KEY", "")
    if not key:
        raise EnvironmentError(
            "Set GOOGLE_PLACES_API_KEY environment variable. "
            "Enable Places API and Place Details in Google Cloud Console."
        )
    return key


def _is_chain(name: str) -> bool:
    """Return True if the business name matches a known chain/franchise."""
    name_lower = name.lower()
    return any(chain in name_lower for chain in EXCLUDED_CHAINS)


def _geocode_location(location: str, api_key: str) -> tuple[float, float]:
    """Convert a ZIP code or city/state string to lat/lng."""
    url = "https://maps.googleapis.com/maps/api/geocode/json"
    resp = requests.get(url, params={"address": location, "key": api_key}, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    if data["status"] != "OK" or not data["results"]:
        raise ValueError(f"Could not geocode location: {location}")
    loc = data["results"][0]["geometry"]["location"]
    return loc["lat"], loc["lng"]


def _parse_address_components(components: list[dict]) -> dict:
    """Extract city, state, zip from Google address components."""
    result = {"city": "", "state": "", "zip": ""}
    for comp in components:
        types = comp.get("types", [])
        if "locality" in types:
            result["city"] = comp["long_name"]
        elif "administrative_area_level_1" in types:
            result["state"] = comp["short_name"]
        elif "postal_code" in types:
            result["zip"] = comp["long_name"]
    return result


def _search_places(
    query: str, lat: float, lng: float, api_key: str
) -> list[dict]:
    """Search Google Places API (Text Search) for businesses."""
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
    params = {
        "query": query,
        "location": f"{lat},{lng}",
        "radius": GOOGLE_PLACES_SEARCH_RADIUS_METERS,
        "type": "establishment",
        "key": api_key,
    }
    results = []
    while True:
        resp = requests.get(url, params=params, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        results.extend(data.get("results", []))
        if len(results) >= GOOGLE_PLACES_MAX_RESULTS_PER_CATEGORY:
            break
        next_token = data.get("next_page_token")
        if not next_token:
            break
        # Google requires a short delay before using the next_page_token
        time.sleep(2)
        params = {"pagetoken": next_token, "key": api_key}

    return results[:GOOGLE_PLACES_MAX_RESULTS_PER_CATEGORY]


def _get_place_details(place_id: str, api_key: str) -> dict:
    """Fetch detailed info for a single place."""
    url = "https://maps.googleapis.com/maps/api/place/details/json"
    fields = (
        "name,formatted_address,formatted_phone_number,"
        "website,rating,user_ratings_total,address_components,place_id"
    )
    resp = requests.get(
        url,
        params={"place_id": place_id, "fields": fields, "key": api_key},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json().get("result", {})


def discover_leads(
    location: str,
    categories: list[str] | None = None,
) -> list[Lead]:
    """
    Discover local service businesses near a location.

    Args:
        location: ZIP code or "City, State" string.
        categories: Business categories to search. Defaults to DEFAULT_CATEGORIES.

    Returns:
        Deduplicated list of Lead objects (chains excluded).
    """
    api_key = _get_api_key()
    cats = categories or DEFAULT_CATEGORIES
    lat, lng = _geocode_location(location, api_key)

    seen_place_ids: set[str] = set()
    leads: list[Lead] = []

    for category in cats:
        query = f"{category} near {location}"
        places = _search_places(query, lat, lng, api_key)

        for place in places:
            pid = place.get("place_id", "")
            if pid in seen_place_ids:
                continue
            seen_place_ids.add(pid)

            name = place.get("name", "")
            if _is_chain(name):
                continue

            # Get full details
            details = _get_place_details(pid, api_key)
            addr_parts = _parse_address_components(
                details.get("address_components", [])
            )

            lead = Lead(
                business_name=name,
                business_type=category,
                phone=details.get("formatted_phone_number", ""),
                address=details.get("formatted_address", ""),
                city=addr_parts["city"],
                state=addr_parts["state"],
                zip=addr_parts["zip"],
                website=details.get("website", ""),
                google_rating=details.get("rating"),
                review_count=details.get("user_ratings_total"),
                place_id=pid,
            )
            leads.append(lead)

    return leads
