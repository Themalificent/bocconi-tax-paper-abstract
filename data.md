# Data series named in the design

All files are in `data/`. "Final" means published after the year closed on 31 March 2026 and not marked "as on date". Parliament links are in `sources.md`.

| Series | Where | Years | Frequency | By state | Is FY2025-26 final? | Copy |
|---|---|---|---|---|---|---|
| Capital loans (SASCI), total approved and released | LS Q.4865 (23.03.2026), Annexure I; checked against LS Q.11 (20.07.2026) | 2020-21 to 2025-26 | yearly | 28 states (+3 UTs in 2025-26) | Yes. Releases add up to the full ₹1,50,000 crore, and the July 2026 answer repeats the figures I compared | `sasci_state_year.csv` |
| Capital loans by scheme part | LS Q.4865, Annexure II | 2020-21 to 2025-26 | yearly | yes | Dated 23.03.2026, a week before year-end, but the parts add up to the same ₹1,50,000 crore | `sasci_state_year_part.csv` |
| School funds (Samagra Shiksha), central share approved and released | LS Q.5783 (30.03.2026) for 2021-24; RS Q.2747 (12.08.2026) for 2024-26 | 2021-22 to 2025-26 | yearly | yes | Yes: the August 2026 answer has no "as on" date. The March 2026 interim figures were much lower (64% released against 78%) | `samagra_state_year.csv`, interim in `samagra_2025-26_as_of_2026-03-27.csv` |
| All centrally sponsored schemes, releases | LS Q.142 (01.12.2025), from the government's payment system PFMS | 2020-21 to 2024-25 | yearly | yes | **No 2025-26 figure found.** Not used for any result | `css_total_state_year.csv` |
| Tax returns (ITR-1, individuals) by income band | LS Q.3623 (11.08.2025) | AY 2020-21 to 2024-25 | yearly | yes | Not needed: the latest year used is before the reform | `itr1_state_band.csv` |
| Finance Commission shares; income tax shared with each state | Receipt Budget 2026-27, Annex 4A | RE 2025-26 | yearly | yes | No: revised estimate. The shares themselves are fixed | `fc15_shares.csv` |
| State output (GSDP) and population | Sixteenth Finance Commission, "Horizontal Devolution.xlsx" | 2023-24 used | yearly | yes | Not used. A new 2022-23 base series for states was due by 30.09.2026 (RS Q.234, 10.08.2026); not checked | `gsdp_pop.csv` |
| Political alignment | Coded in `code/alignment.py` from Wikipedia | 2020-21 to 2025-26 | by day, then yearly | yes | Yes | `alignment.csv` |

Every column taken from the loan, tax return and share tables adds up to the total printed in its source.

## Limits that matter
- **ITR-1 covers only part of all taxpayers.** It leaves out those who file other forms. The published bands start at ₹7.5 lakh, not ₹7 lakh, and do not say who used the new regime.
- **2020-21 and 2021-22 hold almost no non-formula loans** (₹1,101 and ₹539 crore). The estimates start in 2022-23.
- **The parts change every year**, so the abstract compares shares of each year's money, not rupees.
- **2024-25 loans:** the part tables omit Part-XIII (₹1,937 crore). It is recovered as the year's total minus the listed parts and counted as non-formula.
- **Tamil Nadu 2025-26:** ₹362.81 crore of the release was for 2024-25. It is removed from the 2025-26 ratio.
- **School funds are one scheme.** No other scheme was found with approved and released amounts by state for all years; not every ministry was searched.

## In the transcript but not in the abstract
- Monthly state GST and own-tax revenue, December 2024 to August 2025: not collected. The state accounts site (https://cag.gov.in/en/state-accounts-report) lists monthly key indicators.
- Utilisation certificates, state-share payments and SNA-SPARSH status by state and year: no full series looked for. "Compliance" is therefore promised only for the full paper.

## Run it again
`python3 code/build_sasci.py; python3 code/build_fc.py; python3 code/build_rest.py; python3 code/alignment.py; python3 code/verify.py`
With numpy, pandas and openpyxl: `code/gsdp.py`, `code/analysis.py`, `code/robust.py`, `code/triple.py`. Run from the project folder, in this order.
