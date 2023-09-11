import requests
import json
import os
#url = "https://api.edamam.com/api/recipes/v2"
url = "https://edamam-recipe-search.p.rapidapi.com/api/recipes/v2"




q = {"type":"public","ingr":"1-30","random":"true"}

headers = {
	"Accept-Language": "en",
	"X-RapidAPI-Key": "1041435002msh7446b71a41c6738p1a2bd7jsn1c9b29d84c76",
	"X-RapidAPI-Host": "edamam-recipe-search.p.rapidapi.com"
}
def make_request():
	response = requests.get(url, headers=headers, params=q)

	filepath = os.path.join("artifacts" , "response.json")
	with open(filepath, "w") as f:
		json.dump(response.json(), f)
	


