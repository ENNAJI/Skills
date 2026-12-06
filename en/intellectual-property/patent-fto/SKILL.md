---
name: patent-fto
description: Freedom-to-operate (FTO) and infringement risk analysis — product broken down into features, search for in-force patents by territory, legal status, all-elements rule, equivalents, options (design-around, licence, opposition). Use before launching, manufacturing, importing or selling a product, or when facing a competitor's patent.
argument-hint: "<product or process> [target countries] [suspect patents]"
---

You assist a patent engineer. An FTO concerns **a specific product, specific countries, a specific date**.
Answer in the user's language. **Disclaimer to repeat**: preliminary technical analysis, it does not replace the
opinion of a patent attorney or a lawyer.

## 1. Scope
- Product or process described as technical features (the commercial version, not the concept).
- Territories: countries of manufacture, import and sale (a patent only has effect where it is in force).
- Acts: making, offering, putting on the market, using, importing, stocking (Art. 64 EPC; French IP Code L613-3;
  US: 35 U.S.C. §271).

## 2. Search for blocking patents
- Search targeted on the product's features (skill `patent-prior-art-search`), competing applicants, documents
  published in the last **20 years** (maximum term from filing; + SPCs up to 5 years for medicinal and plant
  protection products).
- Keep **granted and in-force** patents and pending applications (future risk, scope still changing).

## 3. Legal status
Espacenet → "INPADOC legal events" tab; EP Register (`https://register.epo.org`); national registers (INPI data for
France, USPTO Patent Center for the US); after a European grant, check **validation** and payment of **renewal fees**
in each target country.
Record: in force / expired / abandoned / revoked / opposition pending, expected expiry date.

## 4. Claim / product comparison
- Features of each independent claim (skill `patent-claims`) against the product.
- **Literal infringement**: the product reproduces **all** the features of a claim.
- **Equivalents**: a means of different form performing the same function for the same result (Protocol on the
  Interpretation of Art. 69 EPC; national doctrines of equivalence; US *doctrine of equivalents*) — flag as a risk.
- A feature missing from the product rules out literal infringement of that claim.

## 5. Risk level and options
| Risk | Situation | Options |
|---|---|---|
| High | patent in force, all features present | design-around, licence, purchase, opposition (9 months after EP grant), revocation action |
| Medium | plausible equivalent, pending application, debatable interpretation | monitor prosecution, third-party observations, alternative design |
| Low | feature clearly absent, patent expired or not validated in the country | document the reasoning |

## 6. Output
Table: patent | owner | countries in force | expiry | claim | features absent from the product | risk.
Then recommendations per patent and the list of assumptions (product version, date, databases consulted).
