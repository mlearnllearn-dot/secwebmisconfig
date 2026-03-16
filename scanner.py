import requests

def scan_website(url: str):
    """
    Scan the given URL for basic web security misconfigurations.
    Returns a dictionary of results.
    """
    results = {}
    try:
        response = requests.get(url, timeout=5)
        headers = response.headers

        results["security_headers"] = {
            "Content-Security-Policy": headers.get("Content-Security-Policy", "Missing"),
            "X-Content-Type-Options": headers.get("X-Content-Type-Options", "Missing"),
            "X-Frame-Options": headers.get("X-Frame-Options", "Missing"),
            "Strict-Transport-Security": headers.get("Strict-Transport-Security", "Missing")
        }

        # CORS header
        results["CORS"] = headers.get("Access-Control-Allow-Origin", "Missing")
    except requests.exceptions.RequestException as e:
        results["error"] = f"Failed to reach URL: {str(e)}"

    return results
