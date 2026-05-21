# ============================================================
# TOPIC 23: REQUESTS LIBRARY — HTTP Made Easy
# ============================================================
# The requests library is the standard for making HTTP requests.
# Install: pip install requests
# ============================================================

# Note: Install requests first: pip install requests
try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("requests not installed. Run: pip install requests")

if REQUESTS_AVAILABLE:
    # ------------------------------------------------------------
    # 23.1 GET REQUESTS
    # ------------------------------------------------------------

    # Basic GET request:
    response = requests.get("https://httpbin.org/get")
    print(f"Status: {response.status_code}")
    print(f"Headers: {dict(response.headers)}")
    print(f"Body: {response.text[:200]}")

    # GET with parameters:
    params = {"q": "python", "page": 1}
    response = requests.get("https://httpbin.org/get", params=params)
    print(f"URL: {response.url}")

    # ------------------------------------------------------------
    # 23.2 POST REQUESTS
    # ------------------------------------------------------------

    # POST with JSON:
    data = {"username": "alice", "password": "secret"}
    response = requests.post("https://httpbin.org/post", json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    # POST with form data:
    form_data = {"name": "Alice", "email": "alice@example.com"}
    response = requests.post("https://httpbin.org/post", data=form_data)

    # ------------------------------------------------------------
    # 23.3 RESPONSE HANDLING
    # ------------------------------------------------------------

    response = requests.get("https://httpbin.org/get")

    # Status code:
    print(response.status_code)    # 200
    print(response.ok)             # True (status < 400)

    # Headers:
    print(response.headers["Content-Type"])

    # Body:
    print(response.text)           # String
    print(response.json())         # Parsed JSON
    print(response.content)        # Bytes

    # ------------------------------------------------------------
    # 23.4 ERROR HANDLING
    # ------------------------------------------------------------

    try:
        response = requests.get("https://httpbin.org/status/404")
        response.raise_for_status()  # Raises exception for 4xx/5xx
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")
    except requests.exceptions.ConnectionError:
        print("Connection failed")
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

    # ------------------------------------------------------------
    # 23.5 HEADERS AND AUTHENTICATION
    # ------------------------------------------------------------

    # Custom headers:
    headers = {
        "Authorization": "Bearer my_token",
        "User-Agent": "MyApp/1.0",
    }
    response = requests.get("https://httpbin.org/get", headers=headers)

    # Basic authentication:
    response = requests.get(
        "https://httpbin.org/basic-auth/user/pass",
        auth=("user", "pass")
    )

    # ------------------------------------------------------------
    # 23.6 SESSIONS
    # ------------------------------------------------------------

    # Sessions persist cookies and settings across requests:
    session = requests.Session()
    session.headers.update({"User-Agent": "MyApp/1.0"})

    response1 = session.get("https://httpbin.org/cookies/set/mycookie/value")
    response2 = session.get("https://httpbin.org/cookies")
    print(response2.json())

    session.close()

    # ------------------------------------------------------------
    # 23.7 TIMEOUTS
    # ------------------------------------------------------------

    try:
        response = requests.get("https://httpbin.org/delay/5", timeout=2)
    except requests.exceptions.Timeout:
        print("Request timed out")

    # ------------------------------------------------------------
    # 23.8 DOWNLOADING FILES
    # ------------------------------------------------------------

    def download_file(url, filename):
        response = requests.get(url, stream=True)
        response.raise_for_status()

        with open(filename, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        print(f"Downloaded: {filename}")

    # ------------------------------------------------------------
    # 23.9 PRACTICAL API CLIENT
    # ------------------------------------------------------------

    class APIClient:
        def __init__(self, base_url, api_key=None):
            self.base_url = base_url
            self.session = requests.Session()
            if api_key:
                self.session.headers["Authorization"] = f"Bearer {api_key}"

        def get(self, endpoint, **kwargs):
            return self._request("GET", endpoint, **kwargs)

        def post(self, endpoint, **kwargs):
            return self._request("POST", endpoint, **kwargs)

        def put(self, endpoint, **kwargs):
            return self._request("PUT", endpoint, **kwargs)

        def delete(self, endpoint, **kwargs):
            return self._request("DELETE", endpoint, **kwargs)

        def _request(self, method, endpoint, **kwargs):
            url = f"{self.base_url}{endpoint}"
            kwargs.setdefault("timeout", 30)

            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()
            return response.json()

    # Example usage:
    # api = APIClient("https://api.example.com", api_key="your_key")
    # users = api.get("/users")
    # user = api.post("/users", json={"name": "Alice"})
