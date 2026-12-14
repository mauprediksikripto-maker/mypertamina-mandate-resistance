# Voice at the announcement, silence at enforcement
Data and code for the manuscript on citizen resistance to the MyPertamina app-based fuel subsidy mandate in Indonesia (Google Play reviews, 2017 to 2026).

Authors: Dedi Irawan, Sudarmaji, Imam Samsudin (Universitas Muhammadiyah Metro).

## Layout
- `data/raw/mypertamina_reviews_YYYY.csv.xz`: all collected MyPertamina reviews (203,791; 09 Aug 2017 to 12 Dec 2026), one file per year. Columns: reviewId, at, score, content, thumbsUpCount, reviewCreatedVersion.
- `data/raw/jmo_reviews_YYYY.csv.xz`: all collected JMO (com.bpjstku) reviews, the control app (312,400; 31 Jan 2023 to 12 Dec 2026), one file per year. Same columns.
- `data/derived/daily_series.csv`: daily review count, one-star count and share, mean rating, per app.
- `data/derived/weekly_series_2021_2026.csv`: weekly series behind the 2021 to 2026 series figure.
- `data/derived/event_shift_estimates.csv`: level-shift estimates at the seven policy events (interrupted time series, difference-in-differences, placebo p-values).
- `code/collect_reviews_play.py`: collection script (google-play-scraper; newest first, 200 per request).
- `code/analysis_notebook.ipynb`: analysis cells (outputs cleared) that build the daily and weekly series, the event estimates and the figures.
- `figures/`: figures as used in the manuscript.

## Notes
- Reviews were collected in December 2026 from the public Google Play pages. Only reviews that still existed at collection are present. Timestamps are as returned by Google Play. No reviewer names were collected.
- Review text belongs to the reviewers and Google Play; it is shared here for verification of the study only.
- The 2021 and 2022 reviews of the earlier four-app dataset come from Isnan and Pardamean (2025), Mendeley Data, https://doi.org/10.17632/7zryc6k76z.3 (CC BY 4.0).
- Read the files with `pandas.concat([pandas.read_csv(f) for f in glob.glob('data/raw/mypertamina_reviews_*.csv.xz')])`; xz is detected from the extension. Files are split by year so that each stays under GitHub's 25 MB browser upload limit.

## Citation and licence
Archived at Zenodo: https://doi.org/10.5281/zenodo.25174927

- Code (`code/`): MIT License, see `LICENSE`.
- Derived series and estimates (`data/derived/`) and figures: CC BY 4.0.
- Review text (`data/raw/`): remains the property of the reviewers and Google Play, and is shared for verification of the study only.
