# Illustrative rules only. Actual eligibility depends on jurisdiction.
def check(age, citizen, licence_requirements_met=False):
    if age < 0:
        raise ValueError("Age must be nonnegative")
    return {
        "Voting (sample rule)": age >= 18 and citizen,
        "Driving (sample rule)": age >= 18 and licence_requirements_met,
        "Adult employment (sample rule)": age >= 18,
    }

if __name__ == "__main__":
    for rule, eligible in check(19, True, True).items():
        print(rule, "Eligible" if eligible else "Not eligible")
