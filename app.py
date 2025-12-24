# -------------- IMPORT -----------
import requests
import json
from tabulate import tabulate

# ---------- STEP-1 DEFINING API INTERFACE --------------
def define_api_interface():
    """
    Demonstrates defining an API interface
    Shows wndpoint URLs
    """
    print("\n ----- Definging API Interfaces -----") #Section header
    api_url = "https://openweathermap.org/weather-assistant?apikey=2b66d153d179e6e186f43640a0b3a177"
    supported_methods = ["GET"] #Allowed HTTP methods

    print(f"API Endpoint:{api_url}")
    print(f"Supported Methods:{supported_methods}")

# ----------- STEP-2: REMOTE API EXAMPLES WITH ERROR HANDLING ------------
def remote_api_example():
    print("\n ----- Remote API Endpoints -----")
    # Example 1:Agify API(Predict Age)
    url_age = "https://api.agify.io?name=micheal"
    try:
        response = requests.get(url_age)
        response.raise_for_status()
        data = response.json()
        print("Agify API Response(Predict Age)")
        print(tabulate(data.items(), headers=["Field","value"]))
    except requests.exceptions.RequestException as e:
        print("Agify API Exception")

    #Example-2
    url_crypto = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    try:
        response = requests.get(url_crypto)
        response.raise_for_status()
        crypto_data = response.json()
        print("\nCoingecko API Response(Bitcoin Price USD):")
        print(tabulate(crypto_data['bitcoin'].items(),headers=["Currency","Price"]))
    except requests.exceptions.RequestException as e:
        print("Error Fetching Coigecko API:",e)
    # Example-3
    url_covid = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid)
        response.raise_for_status()
        covid_data = response.json()
        print(f"\nCOVID-19 Global Cases:{covid_data['cases']:},Deaths:{covid_data['deaths']:,}")
    except requests.exceptions.RequestException as e:
        print("Error Fetching COVID-19 API:",e)
def api_from_command_line():
    """
    demonstarte fetching api data
    """
    print("\n--- API from Command line example---")
    try:
        post_id = input("Enter a post ID (1-100): ")
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response =requests.get(url)
        response.raise_for_status()
        post = response.json()

        print("\n Post Details:")
        print(tabulate(post.items(), headers=["Field","Value"]))
    except requests.exceptions.RequestException as e:
        print("Error Fetching Post :",e)
    except ValueError :
        print("Invalid value. Please enter a numeric post ID")

#step-4
def api_limits_example():
    print("\n ----- API Limits Example -----")
    max_requests_per_minute = 5
    current_requests = 3

    print(f"Max requests allowed per minute:{max_requests_per_minute}")
    if current_requests < max_requests_per_minute:
        print("You can make more requests")
    else:
        print("Requests limit reached. Please wait.")
#step 5
def api_for_js_spa():
    print("\n ----- API For Javascript SPA -----")
    example_js_code = """
    fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-ohLCoWuyR2Y6Af7tAjZfAPqi
    .then(response => response.json())
    .then(data => console.log('Bitcoin Price USD:',data))
    .catch(error => console.error(error));
    """
    print("Example JS code to fetch API data in SPA:\n", example_js_code)
#Step-6 API ON ACTION
def api_on_action_js_spa():
    print("\n ----- API on Action : API For Javascript SPA -----")
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SPA API Demo</title>
    </head>
    <body>
        <h2>Bitcoin Price in USD(via API)</h2>
        <div id="price">Loading....</div>
        <script>
        fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd')
        .then(response => response.json())
        .then(data => {
                document.getElementById("price").innerText ='Bitcoin Price USD:'+data.bitcoin.usd;
        })
        .catch(error => {
                document.getElementById("price").innerText ='Error fetching data;
                console.error(error);
        });
        </script>
</body>
</html>
"""
    file_name = "spa_api_demo.html"
    with open(file_name,"w") as f:
       f.write(html_content)
       print(f"SPA demo HTML file created:{file_name}")
       print("open this file in a browser to see live API data in action")
if __name__ == "__main__":
    print("\n ===== ENHANCED REAL-TIME API INTEGRATION IN PYTHON DEMO ==========")
    define_api_interface()
    remote_api_example()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    api_on_action_js_spa()
    print("n =========== DEMO COMPLETED ============")




