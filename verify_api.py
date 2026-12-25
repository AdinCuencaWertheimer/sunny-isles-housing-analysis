"""Optional Census API cross-check. Use a local environment variable for the key."""
import os
import requests
import pandas as pd
from fetch import tables

for year in (2019, 2024):
    for table in tables:
        df = pd.read_csv(f'data/raw/{year}-{table}.csv',index_col=0)
        fields = [f'{table.upper()}_{s[-3:]}{s[-4]}' for s in df.columns]
        params = {'get':','.join(fields),'for':'place:*','in':'state:12',
                  'key':os.environ['CENSUS_API_KEY']}
        response = requests.get(f'https://api.census.gov/data/{year}/acs/acs5',
                                params=params, timeout=60)
        if not response.ok or not response.text.strip().startswith('['):
            raise RuntimeError('Check Census API access')
        header, *rows = response.json()
        api = pd.DataFrame(rows, columns=header)
        api.index = '1600000US'+api.state+api.place
        values = api.loc[df.index,fields].apply(pd.to_numeric)
        assert (values.to_numpy()==df.to_numpy()).all(), (year,table)
        print(year, table, 'verified')
