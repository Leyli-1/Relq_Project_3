import dns.resolver

def subdomain_enum(domain, wordlist):
    print(f"Scanning subdomains for: {domain}\n")

    for sub in wordlist:
        subdomain = f"{sub}.{domain}"
        try:
            dns.resolver.resolve(subdomain, "A")
            print(f"[+] Found: {subdomain}")
        except:
            pass

if __name__ == "__main__":
    domain = "mylab.local"

    wordlist = []
    with open("subs.txt", "r") as f:
        for line in f:
            wordlist.append(line.strip())

    subdomain_enum(domain, wordlist)
