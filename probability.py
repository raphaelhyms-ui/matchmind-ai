
class ProbabilityEngine:

    def calculate(self, score_a, score_b):
        total = score_a + score_b

        if total <= 0:
            return {
                "error": "Statistiques insuffisantes"
            }

        probability_a = (score_a / total) * 100
        probability_b = (score_b / total) * 100

        return {
            "team_a_probability": round(probability_a, 2),
            "team_b_probability": round(probability_b, 2)
        }


if __name__ == "__main__":
    engine = ProbabilityEngine()

    result = engine.calculate(60, 40)

    print(result)
