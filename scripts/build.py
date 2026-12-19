"""Build data/*.csv from the WHO GHO measles (WHS3_62) and rubella (WHS3_57) JSON in archive/.

Countries go to measles-rubella-cases-by-country.csv, the world and the six WHO regions to
measles-rubella-cases-by-region.csv (World Bank income groups are left out). A year WHO lists without a number
(not reported) is left blank, never 0.

    python3 scripts/build.py
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
DISEASES = {"WHS3_62": "measles_cases", "WHS3_57": "rubella_cases"}
REGIONS = {"GLOBAL": "World", "AFR": "Africa", "AMR": "Americas", "SEAR": "South-East Asia", "EUR": "Europe",
           "EMR": "Eastern Mediterranean", "WPR": "Western Pacific"}


def num(x):
    v = x["NumericValue"]
    return "" if v is None else str(int(v)) if float(v).is_integer() else str(v)


def main():
    names = {c["Code"]: c["Title"] for c in json.loads((ARCHIVE / "countries.json").read_text())["value"]}
    countries, regions = {}, {}
    for code, col in DISEASES.items():
        for x in json.loads((ARCHIVE / f"{code}.json").read_text())["value"]:
            assert x["Dim1"] is None and x["TimeDimType"] == "YEAR", x
            t, area, year = x["SpatialDimType"], x["SpatialDim"], x["TimeDim"]
            if t == "COUNTRY":
                row = countries.setdefault((area, year), {"country_code": area, "country": names[area],
                                                          "who_region": x["ParentLocation"], "year": year})
            elif t in ("GLOBAL", "REGION"):
                row = regions.setdefault((area, year), {"region_code": area, "region": REGIONS[area], "year": year})
            else:
                continue
            assert col not in row, (code, area, year)
            row[col] = num(x)
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    order = list(REGIONS)
    write(out / "measles-rubella-cases-by-country.csv", ["country_code", "country", "who_region", "year", *DISEASES.values()],
          [countries[k] for k in sorted(countries)])
    write(out / "measles-rubella-cases-by-region.csv", ["region_code", "region", "year", *DISEASES.values()],
          [regions[k] for k in sorted(regions, key=lambda k: (order.index(k[0]), k[1]))])
    print(len(countries), "country-years,", len({k[0] for k in countries}), "countries |", len(regions), "region-years")


def write(path, fields, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
