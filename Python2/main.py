import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'b71f0ab6a329f2c24111abff07eb5ab4'
HEADER = {'Content-type' : 'application/json', 'trainer_token': TOKEN }
TRAINER_ID = '37652'
Body_pokemon_create = {
    "name": "Allure",
    "photo_id": 29,
}
Body_pokemon_change = {
    "pokemon_id": "376921",
    "name": "Allure",
    "photo_id": 30
}
Body_pokemon_catch = {
    "pokemon_id": "376921"
}




response_create_pokemon = requests.post(url = f'{URL}/pokemons', headers = HEADER, json = Body_pokemon_create)
print(response_create_pokemon.text)

response_change_name = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = Body_pokemon_change)
print(response_change_name.text)

response_catch_pokemon = requests.post(url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = Body_pokemon_catch)
print(response_catch_pokemon.text)