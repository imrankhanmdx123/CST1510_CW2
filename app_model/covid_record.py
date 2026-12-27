
class COVIDRecord:
    """Represents one COVID-19 record."""

    def __init__(self, country, continent, cases, deaths,
                 recovered, tests, population, active):
        self.country = country
        self.continent = continent
        self.cases = cases
        self.deaths = deaths
        self.recovered = recovered
        self.tests = tests
        self.population = population
        self.active = active

    def to_dict(self):
        """Convert the record into a dictionary."""
        return {
            "country": self.country,
            "continent": self.continent,
            "cases": self.cases,
            "deaths": self.deaths,
            "recovered": self.recovered,
            "tests": self.tests,
            "population": self.population,
            "active": self.active
        }
