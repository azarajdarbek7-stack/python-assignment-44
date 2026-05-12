import os
import csv
import json
from sys import exit

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found.")
            return False

    def create_output_folder(self, folder='output'):
        print("\nChecking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students =[]

    def load(self):
        print("\nLoading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8-sig') as f:
                lines =[line for line in f if line.strip()]
                
                if not lines:
                    return self.students
                    
                delimiter = ';' if ';' in lines[0] else ','
                reader = csv.DictReader(lines, delimiter=delimiter)
                
                if reader.fieldnames:
                    reader.fieldnames =[name.strip() for name in reader.fieldnames]

                for row in reader:
                    self.students.append(row)
                    
            print(f"Data loaded successfully: {len(self.students)} students")
            
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
            
        return self.students

    def preview(self, n=5):
        print(f"\nFirst {n} rows:")
        print("-" * 30)
        for s in self.students[:n]:
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")
        print("-" * 30)

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        countries = list(map(lambda s: s['country'], self.students))
        country_counts = {}

        for country in countries:
            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        sorted_countries = sorted(
            country_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )

        top_3 = sorted_countries[:3]

        self.result = {
            "total_countries": len(country_counts),
            "top_3": top_3,
            "all_countries": country_counts
        }
        
        return self.result

    def print_results(self):
        print("\n------------------------------")
        print("Country Analysis")
        print("------------------------------")
        print(f"Total countries : {self.result['total_countries']}")
        
        print("Top 3 Countries:")
        for i, (country, count) in enumerate(self.result['top_3'], start=1):
            print(f"{i}. {country} : {count}")
        print("------------------------------")

class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4)
            
            print(f"\nResult saved to {self.output_path}")
            
        except Exception as e:
            print("Error saving JSON:", e)

def main():
    fm = FileManager('students.csv')
    if not fm.check_file():
        print('Stopping program.')
        exit()
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()

if __name__ == "__main__":
    main()