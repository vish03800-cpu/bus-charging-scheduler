class PriorityRule:

    def calculate_score(
        self,
        bus,
        operator_counts,
        weights
    ):

        operator_score = operator_counts.get(
            bus.operator,
            0
        )

        score = (
            weights["individual"] * 1
            +
            weights["operator"] * operator_score
            +
            weights["overall"] * 1
        )

        return score