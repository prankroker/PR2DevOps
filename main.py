from csv_reader import CSVReader
from csv_to_json_converter import CSVtoJSONConverter

if __name__ == "__main__":
    csv_url = "https://informer.com.ua/dut/python/import/st_gt.csv"
    json_path = "students.json"
    converter = CSVtoJSONConverter()
    converter.read_and_convert(csv_url,json_path)
