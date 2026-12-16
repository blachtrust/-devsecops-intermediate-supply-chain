import requests 

def make_request():
   return  requests.Request(
      "GET", "https://example.com/health"
   ).prepare()

if __name__ == "__main__":
   print(make_request().url)

