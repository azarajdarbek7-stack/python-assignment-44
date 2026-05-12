import sys
from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import CountryAnalyser

def main():
    file_path = 'students.csv'
    
    fm = FileManager(file_path)
    if not fm.check_file():
        sys.exit()
    fm.create_output_folder()

    dl = DataLoader(file_path)
    dl.load()
    dl.preview()

    analyser = CountryAnalyser(dl.students)
    analyser.analyse()

    report = Report(analyser.result)
    report.print_results()

    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()

if __name__ == "__main__":
    main()