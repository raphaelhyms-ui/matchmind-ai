
class MatchAnalyzer:
    def __init__(self):
        self.supported_sports = [
            "football",
            "basketball",
            "tennis",
            "volleyball",
            "baseball"
        ]

    def analyze(self, team_a, team_b, sport):
        if sport.lower() not in self.supported_sports:
            return {"error": "Sport non pris en charge"}

        return {
            "sport": sport,
            "team_a": team_a,
            "team_b": team_b,
            "status": "Waiting for real statistics",
            "prediction": None,
            "message": "Données nécessaires avant toute prédiction."
        }


if __name__ == "__main__":
    analyzer = MatchAnalyzer()
    result = analyzer.analyze(
        "Team A",
        "Team B",
        "football"
    )
    print(result)
