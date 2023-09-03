import requests
import json
import os
#url = "https://api.edamam.com/api/recipes/v2"
url = "https://edamam-recipe-search.p.rapidapi.com/api/recipes/v2"




q = {"type":"public","ingr":"1-30","random":"true"}

headers = {
	"Accept-Language": "en",
	"X-RapidAPI-Key": "f9a7fd73b3msh02e842207b3a678p1c1c6ajsne9d249552ee9",
	"X-RapidAPI-Host": "edamam-recipe-search.p.rapidapi.com"
}
def make_request():
	response = requests.get(url, headers=headers, params=q)

	filepath = os.path.join("artifacts" , "response.json")
	with open(filepath, "w") as f:
		json.dump(response.json(), f)
	


