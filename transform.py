#converting raw json data to dataframes
#using pandas

#imports
import pandas as pd

#function to transform data
def transform_data(raw_repo):
    #empty array to store records
    records=[]

    #iterating over the raw data and adding to records
    for r in raw_repo:
        records.append({
            "name":r["name"],
            "stars":r["stargazers_count"],
            "forks":r["forks_count"],
            "language":r["language"] or "Unknown",
            "description":r["description"],
            "created_at":r["created_at"]
        })

    #creating a dataframe from records
    df=pd.DataFrame(records)

    #adding domain column
    df["domain"] = df.apply(categorize_data, axis=1)

    #adding popularity score column
    df["popularity_score"] = (df["stars"] * 0.7) + (df["forks"] * 0.3)

    #adding rank column
    df["rank"] = df["popularity_score"].rank(ascending=False)

    #returning the dataframe
    return df

#function to categorize data
def categorize_data(row):
    #converting description and name to lowercase
    description=str(row["description"]).lower()
    name=str(row["name"]).lower()

    # combine both so keywords in either name or description are caught
    combined = description + " " + name

    #checking for keywords in description and name
    if any(word in combined for word in ["machine learning","ai","neural networks","nlp","llm"]):
        return "AI/ML"
    elif any(word in combined for word in ["data","analytics","big data","database"]):
        return "Data Science"
    elif any(word in combined for word in ["security","cybersecurity","encryption"]):
        return "Cyber Security"
    elif any(word in combined for word in ["web","javascript","frontend","react"]):
        return "Web Development"
    elif any(word in combined for word in ["python","java","c++","golang"]):
        return "Programming"
    else:
        return "General"
