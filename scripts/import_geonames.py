import sqlite_utils, sys, pathlib, csv, gzip

DB_PATH = pathlib.Path('data/geonames.sqlite')
fields = ['geonameid','name','asciiname','alternatenames','latitude','longitude','feature class','feature code','country','cc2','admin1','admin2','admin3','admin4','population','elevation','dem','timezone','modification date']

def run(file_path):
    db = sqlite_utils.Database(DB_PATH)
    tbl = db['geonames']
    tbl.create({'geonameid': int, 'name': str, 'country': str, 'latitude': float, 'longitude': float, 'timezone': str}, pk='geonameid', if_not_exists=True)
    opener = gzip.open if str(file_path).endswith('.gz') else open
    with opener(file_path, 'rt', encoding='utf-8') as fh:
        reader = csv.reader(fh, delimiter='\t')
        for row in reader:
            d = dict(zip(fields, row))
            if d['feature class']=='P' and int(d['population'])>0:
                tbl.insert({'geonameid': int(d['geonameid']), 'name': d['name'], 'country': d['country'], 'latitude': float(d['latitude']), 'longitude': float(d['longitude']), 'timezone': d['timezone']}, pk='geonameid', replace=True, alter=True)

if __name__=='__main__':
    if len(sys.argv)!=2:
        print('Usage: python scripts/import_geonames.py /path/to/allCountries.txt')
        sys.exit(1)
    run(sys.argv[1])
