class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        pass

class CountryAnalyser(DataAnalyser):
    def analyse(self):
        countries = [s['country'] for s in self.students]
        counts = {}
        for c in countries:
            counts[c] = counts.get(c, 0) + 1
        
        self.result = {
            "total_students": len(self.students),
            "total_countries": len(counts),
            "top_3": sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3],
            "all_countries": counts
        }
        return self.result