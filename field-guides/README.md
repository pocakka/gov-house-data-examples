# Five household economics studies

By [Attila Rácz-Akácosi](https://gov.house/author/attila-racz-akacosi/) · GOV.HOUSE Press · December 2026

A lower advertised rent can come with higher total costs. A shrinking occupation can still have job openings. Each of these five short exercises checks one claim from a [U.S. field guide](https://gov.house/books/) against the data behind it.

[Listen to GOV.HOUSE Field Notes](audio/README.md) · Five short audio exercises with synthetic narration, transcripts and sources.

## Classroom exercise · Five decisions a monthly budget can hide

Try a 25-minute paired lesson with five editable examples, recorded results and an answer key. Students compare SNAP instructions, price changes, a cash calendar, insurance rates and moving costs. The calculations use only Python 3 and run offline.

[Download the interactive HTML worksheet](https://raw.githubusercontent.com/pocakka/gov-house-data-examples/main/field-guides/GOV-HOUSE-Field-Lab.html) · If the source text appears, save the linked file as HTML and open it locally. You can try the five exercises without installing Python. Answers remain on your device.

[Read the notebook](household-decisions.ipynb) · [View on nbviewer](https://nbviewer.org/github/pocakka/gov-house-data-examples/blob/main/field-guides/household-decisions.ipynb) · [Run a copy in Google Colab](https://colab.research.google.com/github/pocakka/gov-house-data-examples/blob/main/field-guides/household-decisions.ipynb)

## Download the guides

[Choose a PDF or EPUB by title](https://github.com/pocakka/gov-house-data-examples/releases/tag/field-guides-2026-12) or [get the full ZIP](https://github.com/pocakka/gov-house-data-examples/archive/refs/tags/field-guides-2026-12.zip). Open the ZIP’s `field-guides/books` folder for the five guides. Use PDF for fillable forms and EPUB for fixed-layout reading. To run the examples offline, download the study kits separately.

## Run all five checks

From the repository root, use Python 3.10 or later. No packages, API key or personal information are needed.

```sh
python3 field-guides/check.py
```

The script downloads five public research ZIPs listed in [kits.json](kits.json). It verifies the SHA-256 digest before reading selected CSVs in memory. It runs no code from the ZIPs. If a publisher update changes an archive, review the new release before comparing results. See [the recorded output](results.txt).

For offline use, save the five study kits linked below as `US-01.zip` through `US-05.zip` in a folder named `kits`. Then run `python3 field-guides/check.py --offline kits`. These checks reproduce results from the supplied data. They do not independently verify every primary record or predict any household's costs.

## US-01 · [Nobody Told Me I Qualified](https://gov.house/books/nobody-told-me-i-qualified/)

**How many labels lead to the same application task?** Count the first application link label in the USDA directory snapshot for each state and D.C. Of 51 entries, 44 said “Apply for Benefits” and five said “Online Application”. The two other labels appeared once each. The separate New York City route is excluded. Labels may have changed since the December review.

[Download the study kit](https://gov.house/wp-content/uploads/gh-books/nobody-told-me-i-qualified/resources.zip) · [Guide and original PDF](https://gov.house/books/nobody-told-me-i-qualified/)

## US-02 · [The Paycheck That Disappeared](https://gov.house/books/the-paycheck-that-disappeared/)

**How much do spending weights matter?** For each of six categories, multiply the initial monthly amount by the unadjusted U.S. CPI-U change from December 2024 to December 2025. Two hypothetical $3,000 baskets rise by $65.85 and $100.80. The $34.95 difference compares monthly costs at two dates. See pages 36–37 and [BLS Table 2](https://www.bls.gov/news.release/archives/cpi_01132026.htm).

[Download the study kit](https://gov.house/wp-content/uploads/gh-books/the-paycheck-that-disappeared/resources.zip) · [Guide and original PDF](https://gov.house/books/the-paycheck-that-disappeared/)

## US-03 · [Congratulations, You’ve Been Replaced](https://gov.house/books/congratulations-youve-been-replaced/)

**How can a declining occupation still hire?** Filter 54 office occupations on negative projected employment change for 2025–35. All 42 declining occupations have positive projected annual openings, totaling 1,373,600 per year in the published figures. These [BLS projections](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.htm) include replacement needs. They do not count current vacancies.

[Download the study kit](https://gov.house/wp-content/uploads/gh-books/congratulations-youve-been-replaced/resources.zip) · [Guide and original PDF](https://gov.house/books/congratulations-youve-been-replaced/)

## US-04 · [The $47,000 Headache](https://gov.house/books/the-47000-headache/)

**Does the lower cash price also mean the lower plan rate?** Match three outpatient codes across two hospitals for the specified Aetna Commercial plan. For code 73030, Hudson Valley lists a cash price $280.50 higher than Queens and a payer rate $95.24 lower. A posted rate cannot tell a patient what they will owe. These six records are separate from the medical billing case in the book.

[Download the study kit](https://gov.house/wp-content/uploads/gh-books/the-47000-headache/resources.zip) · [Guide and original PDF](https://gov.house/books/the-47000-headache/)

## US-05 · [How Much Does Your ZIP Code Cost You?](https://gov.house/books/how-much-does-your-zip-code-cost-you/)

**When is the cheaper home in the more expensive county?** Group counties by state and metro area. Compare every pair with unequal housing costs. Count a reversal when the lower-housing-cost county has higher modeled total spending. This is a county comparison, separate from the guide's ZIP code rent lookup.

| Household profile | Reversals | Eligible pairs | Share |
|---|---:|---:|---:|
| A · One adult | 329 | 2,636 | 12.48% |
| B · Two earners, two children | 391 | 2,627 | 14.88% |
| C · One parent, one child | 327 | 2,627 | 12.45% |
| D · Retired couple scenario | 245 | 2,637 | 9.29% |

Each profile covers 3,143 counties and equivalents. The counts describe pairs, with larger metro groups contributing more comparisons. Profile D is a GOV.HOUSE scenario. The kit's `Research/METHODS.md` documents the assumptions and data sources.

[Download the study kit](https://gov.house/wp-content/uploads/gh-books/how-much-does-your-zip-code-cost-you/resources.zip) · [Guide and original PDF](https://gov.house/books/how-much-does-your-zip-code-cost-you/)

## Citations and rights

Import one catalogue file for all five guides. Choose [BibTeX](GOV-HOUSE.bib), [CSL JSON](GOV-HOUSE.csl.json) or [RIS](GOV-HOUSE.ris).

The books are free to read. See the copyright, source and production notices in each guide. Generative AI assisted production. The CPI example's data license does not apply to the book series. US–05 adapts the Economic Policy Institute's [2026 Family Budget Calculator](https://www.epi.org/resources/budget/). GOV.HOUSE selected household profiles, modeled retirement costs, calculated indices and compared county pairs. EPI data and adaptations are available under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Keep attribution, indicate changes and share adaptations alike for noncommercial use. Other source terms remain applicable.
