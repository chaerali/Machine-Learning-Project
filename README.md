# Real Estate Analytics: Predicting Airbnb Listing Prices in Tuscany

**Can a host set a fair nightly price from the listing's features alone?**

We scraped **1,331 Airbnb listings** in Tuscany (Florence, Pisa, Siena, Livorno, Arezzo and others), plus **907 Booking.com properties**, and compared linear and tree-based models for predicting price.

*Machine learning group project, MSc Data Science & Business Analytics, Università Bocconi.*  
*Team: Ali Chaer, Claudio Leonelli, Sofia Maselli, Alfredo Mauri.*

## Key results

| Model | Test R² | Train R² | 5-fold CV R² |
|---|---:|---:|---:|
| Linear regression | 0.419 | 0.511 | 0.464 |
| Ridge / Lasso (tuned) | 0.420 | 0.510 | 0.466 |
| **Elastic Net (tuned)** | 0.421 | 0.510 | **0.466** |
| Random Forest (tuned) | **0.457** | 0.647 | 0.450 |
| Gradient Boosting (tuned) | 0.421 | 0.786 | 0.400 |
| Decision Tree (tuned) | 0.218 | 0.688 | 0.244 |

- **Elastic Net** was the most stable model under cross-validation. **Random Forest** scored the best single test split but overfit (train 0.65 vs. test 0.46). Single decision trees overfit badly.
- About 45% of price variance is explained, which suggests the scraped features miss important drivers: exact location (hidden by Airbnb until booking), photos and seasonality.
- **The location effect was estimated from Booking.com**, because Airbnb hides exact addresses. Each extra km from the city centre lowered the price by about **€13**, and each standard deviation of review score raised it by about **€33**. Both are significant at the 1% level.

## Approach

1. **Scraping** (Selenium and BeautifulSoup): Superhost status, review counts and six rating sub-scores, cancellation policy, instant booking, Wi-Fi, and numbers of guests, rooms, beds and bathrooms.
2. **Pre-processing:** scaling of concentrated variables, dropping listings with no reviews or with nulls, removing collinear features, encoding booleans and ordinals.
3. **Inference:** OLS on the full data to read the direction and size of each effect.
4. **Prediction:** train/test split, then Random Search and Grid Search tuning and 5-fold cross-validation.

## Repository structure

```
CODES AND DATASETS/
  scraper.ipynb          Airbnb scraper
  Booking.ipynb          Booking.com scraper
  AIRBNB_FINAL.ipynb     cleaning, inference, models, tuning, Booking.com location model
  airbnb.csv             scraped Airbnb listings
  DATA BOOKING FINAL.csv scraped Booking.com properties
Machine Learning Project.pdf   presentation
prepare_data.py                checks the datasets are in place
```

## Running locally

```bash
python -m pip install -r requirements.txt
python prepare_data.py
jupyter notebook "CODES AND DATASETS/AIRBNB_FINAL.ipynb"
```

`full_data.csv`, the merged intermediate file used by some cells of `Booking.ipynb`, is not committed. Regenerate it with that notebook's collection cells.
