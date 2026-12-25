import requests
import pandas as pd
url = 'https://api.bls.gov/publicAPI/v1/timeseries/data/'
r = requests.post(url,json=dict(seriesid=['CUUR0000SA0'],startyear='2019',endyear='2024'),timeout=20)
r.raise_for_status()
d = pd.DataFrame(r.json()['Results']['series'][0]['data'])
d = d[d.year.isin(['2019','2024']) & (d.period != 'M13')]
print(d.groupby('year').value.apply(lambda x:x.astype(float).mean()))
assert len(d)==24
d[['year','period','value']].to_csv('data/raw/cpi.csv',index=False)
