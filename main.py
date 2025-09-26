from csv_reader import CSVReader
from csv_to_json_converter import CSVtoJSONConverter
from json_reader import JsonReader
from studen_finder import StudentFinder

if __name__ == "__main__":
    csv_url = "https://informer.com.ua/dut/python/import/st_gt.csv"
    json_path = "students.json"
    converter = CSVtoJSONConverter()
    converter.read_and_convert(csv_url,json_path)
    json_reader = JsonReader()
    json_reader.display_data(json_path)

    finder = StudentFinder(json_reader)
    finder.load_data(json_path)
    surname_to_find = "Барченко"
    found_students = finder.find_students_by_surname(surname_to_find)
    finder.display_students_info(found_students)
