import requests
def main (): 
    print("search the Art Institute of chicago")
    artist = input ("wat artist r u looking for ?")
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
        {"q":artist}
        ) 
        response.raise_for_status
    except requests.HTTPError :
        print("couldnt complete the request")
        return
    content = response.json()
    for artwork in content["data"]: 
       print(f"* {artwork["title"]}")
main()