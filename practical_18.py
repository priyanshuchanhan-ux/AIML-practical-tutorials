rules = [
    ({"engine_wont_start", "lights_dim"}, "Possible weak battery"),
    ({"engine_wont_start", "lights_bright"}, "Possible starter fault"),
    ({"engine_overheats", "coolant_low"}, "Possible coolant shortage"),
]

def diagnose(symptoms):
    return [diagnosis for conditions, diagnosis in rules
            if conditions <= set(symptoms)]

if __name__ == "__main__":
    print(diagnose({"engine_wont_start", "lights_dim"}) or ["No matching rule"])
