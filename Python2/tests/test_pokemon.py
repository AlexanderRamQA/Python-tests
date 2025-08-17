import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'b71f0ab6a329f2c24111abff07eb5ab4'
HEADER = {'Content-type' : 'application/json', 'trainer_token': TOKEN }
TRAINER_ID = '37652'

def test_status_code():
    response = requests.get(url = f'{URL}/trainers', params = {'trainer_id': TRAINER_ID})
    assert response.status_code == 200

def test_trainer_name():
    response_trainer_name = requests.get(url = f'{URL}/trainers', params = {'trainer_id': TRAINER_ID})
    assert response_trainer_name.json()['data'][0]['trainer_name'] == 'Белиар'