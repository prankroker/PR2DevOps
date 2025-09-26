import csv
import requests
from io import StringIO
from data_reader import DataReader

class CSVReader(DataReader):
    def read_data(self,path):
        response = requests.get(path)
        response_text = StringIO(response.content.decode('utf-8-sig'))
        reader = csv.DictReader(response_text, delimiter=',')
        return list(reader)
