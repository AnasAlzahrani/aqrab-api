"""Aqrab Python Client — Methodology Critique API"""

import requests
from typing import Optional

class Aqrab:
    """Simple client for the Aqrab Methodology Critique API."""
    
    BASE_URL = "https://aqrab.ai/api/v1"
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            "X-API-Key": api_key,
            "Content-Type": "application/json"
        })
    
    def critique(self, text: str, title: Optional[str] = None) -> dict:
        """
        Analyze study methodology and return structured critique.
        
        Args:
            text: Study methods section, abstract, or full paper text.
            title: Optional paper title for context.
        
        Returns:
            dict with studyDesign, biasFlags, rigorScore, recommendations, etc.
        """
        payload = {"text": text}
        if title:
            payload["title"] = title
        
        response = self.session.post(f"{self.BASE_URL}/critique", json=payload)
        response.raise_for_status()
        return response.json()
    
    def get_key(email: str, name: str = "My App") -> dict:
        """Generate a free API key."""
        response = requests.post(
            f"https://aqrab.ai/api/v1/keys",
            json={"email": email, "name": name}
        )
        response.raise_for_status()
        return response.json()


# CLI usage
if __name__ == "__main__":
    import sys
    import json
    
    if len(sys.argv) < 3:
        print("Usage: python aqrab.py <api_key> <text>")
        print("       python aqrab.py --get-key <email>")
        sys.exit(1)
    
    if sys.argv[1] == "--get-key":
        result = Aqrab.get_key(sys.argv[2])
        print(f"API Key: {result['key']}")
        print("Save this — it won't be shown again.")
    else:
        client = Aqrab(sys.argv[1])
        result = client.critique(" ".join(sys.argv[2:]))
        print(json.dumps(result, indent=2))
