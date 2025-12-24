import requests
from tabulate import tabulate


def define_api_interface():
    print("\n--- Defining API Interface ---")

    api_url = "https://api.openweathermap.org/data/2.5/weather"
    supported_methods = ["GET"]

    print(f"API Endpoint: {api_url}")
    print(f"Supported Methods: {supported_methods}")

    print("\n--- Remote API Examples ---")

    # Agify API
    try:
        response = requests.get("https://api.agify.io/?name=michel")
        response.raise_for_status()
        data = response.json()
        print("\nAgify API Response:")
        print(tabulate(data.items(), headers=["Field", "Value"], tablefmt="grid"))
    except requests.exceptions.RequestException as e:
        print("Agify API error:", e)

    # CoinGecko API
    try:
        response = requests.get(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        )
        response.raise_for_status()
        crypto_data = response.json()
        print("\nBitcoin Price (USD):")
        print(tabulate(crypto_data["bitcoin"].items(),
                       headers=["Currency", "Price"], tablefmt="grid"))
    except requests.exceptions.RequestException as e:
        print("CoinGecko API error:", e)

    # COVID API
    try:
        response = requests.get("https://disease.sh/v3/covid-19/all")
        response.raise_for_status()
        covid_data = response.json()
        print("\nCOVID-19 Global Stats:")
        print(tabulate(covid_data.items(),
                       headers=["Field", "Value"], tablefmt="grid"))
    except requests.exceptions.RequestException as e:
        print("COVID API error:", e)


def api_from_command_line():
    print("\n--- API from Command Line Example ---")

    try:
        post_id = int(input("Enter a post ID (1–100): "))
        if not 1 <= post_id <= 100:
            raise ValueError

        response = requests.get(
            f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        )
        response.raise_for_status()
        post = response.json()
        print(tabulate(post.items(),
                       headers=["Field", "Value"], tablefmt="grid"))
    except ValueError:
        print("Invalid input.")
    except requests.exceptions.RequestException as e:
        print("Post API error:", e)


def api_limits_example():
    print("\n--- API Limits Example ---")

    max_requests_per_minute = 5
    current_requests = 3

    print(f"Max allowed: {max_requests_per_minute}")
    print(f"Current used: {current_requests}")

    if current_requests < max_requests_per_minute:
        print("You can make more requests.")
    else:
        print("Rate limit reached.")


def api_for_js_spa():
    print("\n--- API in JavaScript SPA ---")

    js_code = """
fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd')
  .then(res => res.json())
  .then(data => console.log(data.bitcoin.usd))
  .catch(err => console.error(err));
"""
    print(js_code)


def api_on_action_js_spa():
    print("\n--- API on Action Javascript SPA Demo ---")

    html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>SPA API Demo</title>
</head>
<body>
    <h2>Bitcoin price in USD</h2>
    <button onclick="fetchPrice()">Get Price</button>
    <div id="price">Click the button</div>

    <script>
        function fetchPrice() {
            fetch("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd")
                .then(res => res.json())
                .then(data => {
                    document.getElementById("price").innerText =
                        "Bitcoin Price: $" + data.bitcoin.usd;
                })
                .catch(err => {
                    document.getElementById("price").innerText = "Error";
                    console.error(err);
                });
        }
    </script>
</body>
</html>
"""

    file_name = "spa_api_demo.html"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"SPA demo HTML file created: {file_name}")
    print("Open this file in a browser.")


if __name__ == "__main__":
    print("\n===== ENHANCED REAL-TIME API INTEGRATION IN PYTHON DEMO =====")

    define_api_interface()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    api_on_action_js_spa()

    print("\n===== DEMO COMPLETED =====")
