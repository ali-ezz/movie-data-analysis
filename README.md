# Movie Data Analysis

A team project that cleans a table of movie metadata and studies it with exploratory charts, feature selection, hypothesis tests and PCA.

![Correlation heatmap: revenue correlates with vote count (0.76) and budget (0.71), while rating has only a weak correlation with budget (0.05)](docs/images/correlation_heatmap.png)

## What it does

`data/movies.csv` holds 4,803 movies with budget, revenue, genres, release date, runtime, ratings and other TMDB fields. The analysis lives in `movie_analysis_pipeline.ipynb`, and `run_analysis.py` runs it as a plain script.

## Features

- Data cleaning: missing values, duplicates, budget and revenue, release dates, genre parsing
- Exploratory analysis: distributions, genre frequency, budget against revenue, correlations, trends over time
- Feature creation, encoding and scaling
- Feature selection with correlation, Lasso and recursive feature elimination
- A normal fit of ratings and four hypothesis tests
- PCA with a scree plot, K-Means clustering and a genre similarity chart

![PCA scatter plot of the first two components, coloured by five genres](docs/images/pca_2d_visualization.png)

## Setup and run

```bash
git clone https://github.com/ali-ezz/movie-data-analysis.git
cd movie-data-analysis
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the script. It writes `movies_cleaned.csv` and rewrites the charts in `docs/images/`:

```bash
python run_analysis.py
```

Or open the notebook:

```bash
jupyter notebook movie_analysis_pipeline.ipynb
```

Run the two data loading tests from the repository root:

```bash
pytest -q
```

`extract_script.py` exports the notebook code to `notebook_export.py`. The export does not include the non-interactive plotting setup or the `display` helper at the top of `run_analysis.py`.

## Results

From one run of `python run_analysis.py` on this data (Python 3.14.7, versions in `requirements.txt`):

- 4,802 movies remain after cleaning
- Ratings fitted as a normal distribution: mean 6.09, standard deviation 1.19; the fitted probability of a rating above 7 is 0.2233
- PCA needs 4 components to explain at least 90% of the variance of 6 features

| Test | Statistic | p-value | Script's conclusion |
|---|---|---|---|
| Action vs Drama ratings | -9.85 | 2.3e-22 | Ratings differ |
| Summer vs non-summer revenue | 4.03 | 2.9e-05 | Summer is higher |
| Genre vs profitability | 53.56 | 6.7e-05 | Dependent |
| ANOVA, ratings of the top 5 genres | 59.91 | 4.6e-49 | Means differ |

## What was checked

- `python run_analysis.py` finished without errors from the repository root
- The two tests passed
- All notebook code cells ran in order with plain Python in a temporary copy, after removing two stray characters that caused syntax errors
- Not verified: running the notebook inside Jupyter (the kernel did not start in the test environment), `extract_script.py`, and the statistical choices themselves. The outputs saved in the notebook were not regenerated

## Limitations

- When genres are plain space-separated text, as in this file, the parser splits on spaces, so a two-word genre such as "Science Fiction" is counted as two genres
- The final selected feature set includes the `id` column, which is an identifier and should not be used as a predictor
- The repository does not record where `movies.csv` was downloaded from
- There is no dashboard or web app

## Project structure

```text
.
├── data/movies.csv
├── docs/images/                    charts written by the script
├── tests/test_data_loading.py
├── movie_analysis_pipeline.ipynb
├── run_analysis.py
├── extract_script.py
├── requirements.txt
└── LICENSE
```

## Team

Team project. This repository is a fork of [Ahmedbakr78/MR---Movie-Analytics-Dashboard-Cinematics-Dashboard-](https://github.com/Ahmedbakr78/MR---Movie-Analytics-Dashboard-Cinematics-Dashboard-), which may have changed since the fork.

Members in the commit history:

- [Ahmedbakr78](https://github.com/Ahmedbakr78)
- [ali-ezz](https://github.com/ali-ezz) (Ali Alyan)

## License

GNU Affero General Public License v3.0, the license of the parent repository. See [LICENSE](LICENSE).
