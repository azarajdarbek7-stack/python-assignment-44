class Report:
    def __init__(self, result):
        self.result = result

    def print_results(self):
        print("\n------------------------------")
        print("Country Analysis")
        print("------------------------------")
        print(f"Total countries : {self.result['total_countries']}")
        print("Top 3 Countries:")
        for i, (country, count) in enumerate(self.result['top_3'], 1):
            print(f"{i}. {country} : {count}")
        print("------------------------------")