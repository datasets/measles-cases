# Fact check: measles-cases

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks against `archive/WHS3_62.json` (measles) and `WHS3_57.json` (rubella): world measles 1980 3,852,242; 2016 132,490 (lowest 2010-2018); 2019 874,099; 2021 123,152 (series low); 2023 669,083; 2024 476,412; 2025 411,913 (-89% vs 1980). Americas (AMR) 2024 165, 2025 12,380; Mexico 2024 7, 2025 6,579; Canada 2024 147, 2025 5,072; USA has no 2019, 2022, 2024, 2025 values, and 2020 1,275 (CDC 2019: 1,274). COD 2024 109,419, 2025 89,100; IDN 2025 36,590; YEM 2025 32,448. EUR 2024 151,040 (KAZ 28,147; ROU 25,505), 2025 38,686. 214 countries, 10,532 country-years; 22 countries with no 2025 figure (10 blank, 12 no row). AMR 2018 15,713, 2019 21,971, 2020 9,996. EUR 2025 led by Kyrgyzstan 8,962.

Claims not in the data: the licence (WHO copyright page), the CDC US counts, WHO's mid-year update timing.
