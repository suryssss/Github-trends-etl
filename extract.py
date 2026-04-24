#pulling data from github repo
#4 steps 
#1. call github API
#2. receive json format response
#3. return the dataframe

#imports
import requests
from dotenv import load_dotenv
import os

load_dotenv()

#Calling Github API
def extract_github_data():
    url='https://api.github.com/search/repositories'
    params={
        "q":"stars>1000 created:>2024-01-01",
        "sort":"stars",
        "order":"desc",
        "per_page":100
    }

    #adding github token into the request header
    headers={"Authorization":f"token {os.getenv('GITHUB_TOKEN')}"}

    response=requests.get(url,params=params,headers=headers)

    # Check if the request was successful
    if response.status_code != 200:
        print(f"[ERROR] GitHub API returned status {response.status_code}")
        raise Exception(f"GitHub API error: {response.status_code}")

    #receiving data in json format
    data=response.json()

    # Check if items key exists
    if "items" not in data:
        raise Exception(f"[ERROR] Unexpected API response: {data}")

    print(f"[SUCCESS] Fetched {len(data['items'])} repositories from GitHub")

    #returning the data
    return data["items"]