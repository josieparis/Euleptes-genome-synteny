#!/usr/bin/env python3
## colour the links by E. europaea chromosome, so the colours match in the top and bottom halves of Figure 3
## writes results/hbin_eeur.colour.link and results/eeur_tror.colour.link

## run from the main folder
colours = {"1": "#EA9D9B", "2": "#ADC0EE", "3": "#BEDF8C", "4": "#EFA8E3", "5": "#92E0D1", "6": "#EAC89F",
           "7": "#B5A1E9", "8": "#A6EA9F", "9": "#E99CB3", "10": "#A7D2EA", "11": "#D7DD89", "12": "#E2AAED",
           "13": "#93E1B7", "14": "#EFB6A5", "15": "#A3A8E9", "16": "#BBE79C", "17": "#E89ACB", "18": "#A0E5E6",
           "19": "#E1CB8D", "20": "#CDADEF", "21": "#94E29E"}

## col is the column with the E. europaea chromosome
for name, col in [("hbin_eeur", 3), ("eeur_tror", 0)]:
    out = open(f"results/{name}.colour.link", "w")
    for line in open(f"results/{name}.link"):
        f = line.split()
        c = colours[f[col]]
        print(line.strip(), "fill=" + c, "stroke=" + c, sep="\t", file=out)
    out.close()
