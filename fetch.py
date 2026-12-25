"""Download official ACS tables and preserve original columns for four places."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests

places = ['1269555','1202681','1203275','1245025']
tables = ['b25077','b25064','b25088','b19013','b25003','b25070']
def download(pair):
    year, table = pair
    folder = 'prototype' if year == 2019 else 'table-based-SF/data'
    url = f'https://www2.census.gov/programs-surveys/acs/summary_file/{year}/{folder}/5YRData/acsdt5y{year}-{table}.dat'
    target = Path(f'data/raw/{year}-{table}.csv')
    if target.exists():
        return
    response = requests.get(url,timeout=100)
    response.raise_for_status()
    lines = response.content.splitlines()
    rows = [line for line in lines if line.startswith(tuple(('1600000US'+p).encode() for p in places))]
    print(year,table,lines[0][:120],rows[:1],flush=True)
    assert len(rows)==4, (len(rows),next((x for x in lines if b'US1269555' in x),None))
    target.write_bytes(b'\n'.join([lines[0],*rows]).replace(b'|',b',')+b'\n')
if __name__ == '__main__':
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(download,[(y,t) for y in [2019,2024] for t in tables]))
