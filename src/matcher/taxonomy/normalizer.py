
import json
import re
from pathlib import Path


# Load taxonomy from the project data folder
BASE_DIR = Path(__file__).resolve().parents[3]
TAXONOMY_PATH = BASE_DIR / "data" / "taxonomy.json"

with open(TAXONOMY_PATH, "r", encoding="utf-8") as file:
    TAXONOMY = json.load(file)


def extract_skills(text: str) -> dict:
    """
    Extract canonical skills and matched aliases from text.
    """

    canonical_skills = set()
    matched_aliases = set()

    # Handle empty or invalid input
    if not isinstance(text, str) or not text.strip():
        return {
            "canonical_skills": [],
            "matched_aliases": []
        }

    # Check every canonical skill and its aliases
    for canonical, aliases in TAXONOMY.items():

        for alias in aliases:

            # Escape special regex characters
            escaped_alias = re.escape(alias)

            # Allow flexible spaces between words
            escaped_alias = escaped_alias.replace(r"\ ", r"\s+")

            # Safe token boundaries
            pattern = (
                r"(?<![A-Za-z0-9_+#.])"
                + escaped_alias
                + r"(?![A-Za-z0-9_+#.])"
            )

            # Find matching aliases without case sensitivity
            matches = re.finditer(pattern, text, re.IGNORECASE)

            for match in matches:
                canonical_skills.add(canonical)
                matched_aliases.add(match.group())

    return {
        "canonical_skills": sorted(canonical_skills),
        "matched_aliases": sorted(matched_aliases, key=str.lower)
    }
