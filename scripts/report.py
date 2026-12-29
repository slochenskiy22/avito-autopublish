import os, requests

r = requests.post('https://api.avito.ru/token', data={
    'grant_type': 'client_credentials',
    'client_id': os.environ['AVITO_CLIENT_ID'],
    'client_secret': os.environ['AVITO_CLIENT_SECRET']})
token = r.json()['access_token']
rep = requests.get('https://api.avito.ru/autoload/v2/reports/last_completed_report',
                   headers={'Authorization': f'Bearer {token}'})
print(rep.text)
