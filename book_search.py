
import requests
def main ():
    book = input ("what book are you looking for ? ")
    try:
        response = requests.get("https://openlibrary.org/search.json", {"q":book, "limit":5})
        response.raise_for_status()
    except requests.HTTPError:
        print("couldnt complete the request")
        return
    data = response.json()
    for number, result in enumerate(data["docs"], start=1):
       year = result.get("first_publish_year", "Unknown")
       publisher = result.get("publisher", ["Unknown"])
       title = result.get("title", "Unknown")
       
       print(f"{number}. Title: {title}, Year:({year}). Publisher: {', '.join(publisher)}")


 
main()


