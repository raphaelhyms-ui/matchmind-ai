
class DataManager:

    def prepare_match(self, sport, team_a, team_b, statistics=None):

        if not sport or not team_a or not team_b:
            return {"error": "Match information is incomplete"}

        if team_a == team_b:
            return {"error": "Teams must be different"}

        return {
            "sport": sport.lower(),
            "team_a": team_a,
            "team_b": team_b,
            "statistics": statistics or {},
            "data_status": "pending_verification"
        }

    def validate_statistics(self, statistics):

        if not isinstance(statistics, dict):
            return False

        if not statistics:
            return False

        return all(
            isinstance(value, (int, float)) and value >= 0
            for value in statistics.values()
        )


if __name__ == "__main__":
    manager = DataManager()

    match = manager.prepare_match(
        "football",
        "Team A",
        "Team B"
    )

    print(match)
