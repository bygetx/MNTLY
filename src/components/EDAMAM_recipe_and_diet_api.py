import requests
import json
import os
#url = "https://api.edamam.com/api/recipes/v2"
url = "https://edamam-recipe-search.p.rapidapi.com/api/recipes/v2"





headers = {
	"Accept-Language": "en",
	"X-RapidAPI-Key": "c49fc7be20msh363ec12e8a27e8ep1d0cd6jsn06810be74f30",
	"X-RapidAPI-Host": "edamam-recipe-search.p.rapidapi.com"
}
def make_request():
	q = {"type":"public","ingr":"1-30","random":"true"}
	response = requests.get(url, headers=headers, params=q)

	filepath = os.path.join("artifacts" , "response.json")
	with open(filepath, "w") as f:
		json.dump(response.json(), f)
	


