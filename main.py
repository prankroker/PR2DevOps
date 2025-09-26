from csv_reader import CSVReader

if __name__ == "__main__":
    csv_url = "https://informer.com.ua/dut/python/import/st_gt.csv"
    csv_reader = CSVReader()
    data = csv_reader.read_data(csv_url)
    for row in data:
        print(row)
