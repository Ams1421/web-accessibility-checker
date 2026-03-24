import requests
import urllib.parse   # ✅ NEW

API_KEY = "38mcpfs96440"

def check_with_wave(url):
    # ✅ Encode URL properly
    encoded_url = urllib.parse.quote(url, safe='')

    wave_url = f"https://wave.webaim.org/api/request?key={API_KEY}&url={encoded_url}"

    try:
        response = requests.get(wave_url)
        response.raise_for_status()
        data = response.json()

        print("API RESPONSE:", data)

        # 🔴 Check if API returned error
        if "status" in data and "error" in data["status"]:
            return {
                "errors": 0,
                "warnings": 0,
                "error_message": data["status"]["error"]
            }

        categories = data.get("categories", {})

        errors = categories.get("error", {}).get("count", 0)
        alerts = categories.get("alert", {}).get("count", 0)
        contrast = categories.get("contrast", {}).get("count", 0)

        warnings = alerts + contrast

        return {
            "errors": errors,
            "warnings": warnings
        }

    except Exception as e:
        return {
            "errors": 0,
            "warnings": 0,
            "error_message": str(e)
        }