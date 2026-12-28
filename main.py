"""Weekly cashflow forecast and scenario planner.

Deterministic, standard library only. Synthetic demo data only.
"""


def weekly_forecast(opening_cash, weeks):
    """Return running cash for each forecast week."""
    cash = float(opening_cash)
    result = []
    for week in weeks:
        movement = float(week["cash_in"]) - float(week["cash_out"])
        cash = round(cash + movement, 2)
        result.append({"week": week["week"], "movement": round(movement, 2), "cash": cash})
    return result


def scenario_forecast(opening_cash, weeks, collection_delay_weeks=0, collection_rate=1.0):
    """Shift and scale collections, then forecast cash by week."""
    adjusted = []
    for index, week in enumerate(weeks):
        source = index - collection_delay_weeks
        collected = float(weeks[source]["cash_in"]) * collection_rate if source >= 0 else 0.0
        adjusted.append({"week": week["week"], "cash_in": collected, "cash_out": week["cash_out"]})
    return weekly_forecast(opening_cash, adjusted)


def buffer_flags(forecast, safety_buffer):
    """Flag weeks below the safety buffer."""
    return [row["week"] + ": cash below safety buffer" for row in forecast if row["cash"] < safety_buffer]


def lowest_cash_week(forecast):
    """Return the week with the lowest forecast cash."""
    return min(forecast, key=lambda row: row["cash"])


def demo_weeks():
    return [
        {"week": "2027-W05", "cash_in": 42000, "cash_out": 61000},
        {"week": "2027-W06", "cash_in": 38000, "cash_out": 24000},
        {"week": "2027-W07", "cash_in": 51000, "cash_out": 73000},
        {"week": "2027-W08", "cash_in": 46000, "cash_out": 29000},
    ]


def main():
    weeks = demo_weeks()
    base = weekly_forecast(180000, weeks)
    delayed = scenario_forecast(180000, weeks, collection_delay_weeks=1, collection_rate=0.9)
    print("Cashflow forecast scenarios")
    for row, slow in zip(base, delayed):
        print(row["week"], "base cash", row["cash"], "delayed cash", slow["cash"])
    print("Lowest base week:", lowest_cash_week(base))
    print("Buffer flags:", buffer_flags(delayed, 50000) or "none")


if __name__ == "__main__":
    main()
