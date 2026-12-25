from itertools import product

def joint(b, e, a, j, m):
    pb, pe = 0.001, 0.002
    pa = {(True, True): 0.95, (True, False): 0.94,
          (False, True): 0.29, (False, False): 0.001}[b, e]
    pj = 0.90 if a else 0.05
    pm = 0.70 if a else 0.01
    return ((pb if b else 1-pb) * (pe if e else 1-pe)
            * (pa if a else 1-pa) * (pj if j else 1-pj)
            * (pm if m else 1-pm))

def burglary_given_calls():
    numerator = denominator = 0.0
    for b, e, a in product((False, True), repeat=3):
        p = joint(b, e, a, True, True)
        denominator += p
        if b:
            numerator += p
    return numerator / denominator

if __name__ == "__main__":
    print("Joint:", joint(True, False, True, True, True))
    print("P(burglary | both calls):", burglary_given_calls())
