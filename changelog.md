# Changelog

## v1.0.0 — 21 December 2026

- First release.
- Every clock change in Egypt since 1940 from the IANA time zone database (Africa/Cairo): 144 changes, 72 forward and 72 back.
- Daylight-saving days for each year 1940–2031, with the three abolitions marked: 1946–1956, 2011–2013, 2015–2022.
- Next change, longest stretch without daylight saving (1946–1956) and longest single year (214 days, 1943).
- Arabic and English, no API, no network. `python3 verify.py` checks the page against a fresh read of tzdata.
