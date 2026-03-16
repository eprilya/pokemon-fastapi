from fastapi import FastAPI
from pydantic import BaseModel
import requests
import random
import string

from database import engine, SessionLocal
from models import Ability, Base


# create table
Base.metadata.create_all(bind=engine)

app = FastAPI()


# schema request
class AbilityRequest(BaseModel):
    pokemon_ability_id: int


# create raw_id
def generate_raw_id():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=13))


# create user_id
def generate_user_id():
    return random.randint(1000000, 9999999)


@app.post("/ability")
def get_pokemon_ability(data: AbilityRequest):

    ability_id = data.pokemon_ability_id

    # call API pokemon
    url = f"https://pokeapi.co/api/v2/ability/{ability_id}"
    
    #check call API
    print("Calling API:", url)

    response = requests.get(url)

    if response.status_code != 200:
        return {"error": "Ability not found"}

    ability_data = response.json()

    # normalize effect_entries
    effect_text = ""
    short_effect = ""
    language_data = ""

    for entry in ability_data["effect_entries"]:
        if entry["language"]["name"] == "en":
            effect_text = entry["effect"]
            short_effect = entry["short_effect"]
            language_data = str(entry["language"])
            break

    #check normalize
    print("Effect text:", effect_text)

    # get pokemon names
    pokemon_names = []

    for p in ability_data["pokemon"]:
        pokemon_names.append(p["pokemon"]["name"])

    # generate id
    raw_id = generate_raw_id()
    user_id = generate_user_id()

    # save into db
    db = SessionLocal()

    ability_row = Ability(
        raw_id=raw_id,
        user_id=user_id,
        pokemon_ability_id=ability_id,
        effect=effect_text,
        language=language_data,
        short_effect=short_effect
    )

    db.add(ability_row)
    db.commit()

    return {
        "raw_id": raw_id,
        "user_id": user_id,
        "pokemon_names": pokemon_names
    }