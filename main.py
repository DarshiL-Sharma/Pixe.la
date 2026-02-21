import requests
from datetime import datetime

pixela_endpoint = "https://pixe.la/v1/users"
USERNAME = "<USER NAME>"   # your username
TOKEN = "<TOKEN>"       # you can make your own token here!
GRAPH_ID = "<GRAPH ID>"     # you can make your own GRAPH ID  here!
# https://pixe.la/v1/users/<USER NAME>/graphs/<GRAPH ID>.html
user_params ={      # Terms and condition
    "token":TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor":"yes"
}

graph_endpoint= f"{pixela_endpoint}/{USERNAME}/graphs"  # Endpoint  , We will update further


# Graph_config can be customised!
graph_config = {        # Graph configuration , For more details visit https://docs.pixe.la/entry/post-graph
    "id": "graph1",
    "name": "Cycling Graph",
    "unit": "Km",
    "type": "float",
    "color": "ajisai" # the words are in japanese!
}

headers = {
    "X-USER-TOKEN":TOKEN
}
today = datetime.now()

pixel_data = {
    "date":today.strftime("%Y%m%d") ,  # To convert date in yyyyMMdd formate!
    "quantity":input("How many bananas do you eat today")  # You can track whatever you want to track!
}

pixel_creation_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{today.strftime('%Y%m%d')}" # creation endpoint
new_pixel_data = {
    "quantity":"4.5"
}
response = requests.post(url = pixel_creation_endpoint,json = new_pixel_data,headers = headers)
print(response.text) # This is response text just for clarification that the graph is updated

