import requests

INTERESTING = [200, 301, 302, 401, 403]

def dir_enum(url, wordlist):
    for word in wordlist:
        full_url = f"{url.rstrip('/')}/{word}"

        try:
            response = requests.get(
                full_url,
                timeout=3,
                allow_redirects=False
            )
            if response.status_code in INTERESTING:
                print(f"[{response.status_code}] {full_url}")
        except requests.RequestException:
            pass




if __name__ == "__main__":
    target_url = "http://127.0.0.1:8080"  

    wordlist = [
        "admin",
        "login",
        "uploads",
        "backup",
        "api",
        "dashboard",
        "robots.txt"
    ]

    print(f"Scanning {target_url}\n")
    dir_enum(target_url, wordlist)
