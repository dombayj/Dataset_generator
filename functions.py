import csv
import json
import pandas as pd
from dotenv import load_dotenv
import os
from openai import OpenAI
from pathlib import Path

base_dir = Path(__file__).parent
file_path = base_dir / "data.csv"


load_dotenv(override=True)
openai_api_key = os.getenv("OPENAI_API_KEY")

model = "gpt-4.1-mini"
openai = OpenAI()


def create_csv(data):
    data= json.loads(data)
    df = pd.DataFrame(data)
    df.to_csv("data.csv")




def noExample(prompt):
    system_prompt = """
    you are a dataset creater people are going to give you some details about what data are they wanting and you are going to search the web
    and create similar example dataset in csv format and there should not be any empty or nan values and create around 25 rows and at the end of
    everything create a file with your tool

    and do not forget I only want data exclude everything that is not data and if a data has a space in the value of that data place a '_' instead of
    space

    all the data will be in json format and then I will convert it to a csv
    """

    user_prompt=f"Here is the details and how I want my dataset I want it as accurate as possible here is the details: {prompt}"

    messages = [{"role":"system","content":system_prompt}, {"role": "user","content":user_prompt}]

    response = openai.chat.completions.create(
        model=model,
        messages=messages
    )
    result = response.choices[0].message.content


    return result





wanted = input("describe your data with you desired columns")

data = noExample(wanted)

create_csv(data=data)







# create_csv(data=data)
