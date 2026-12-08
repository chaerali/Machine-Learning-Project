# Real Estate Analytics: Rental Price Prediction

## 1. Project Introduction and Aim

This project studies rental-property pricing using machine-learning algorithms trained on Airbnb and Booking listing data. Its research objective is to predict a suitable listing price from property and platform features.

The project identifies a practical pricing problem: generic platform guidelines often recommend using prices of similar properties, but this approach is not always efficient. The proposed solution is to train predictive models on scraped listing data and retrain them as new observations become available.

## 2. Data Used

The project used listing data collected from Airbnb and Booking. Booking data was considered auxiliary: because an exact Airbnb listing location is not available until booking, information from a similar platform was used to estimate the impact of location on price.

The repository includes:

- `CODES AND DATASETS/airbnb.csv`
- `CODES AND DATASETS/DATA BOOKING FINAL.csv`
- The scraping notebooks `scraper.ipynb` and `Booking.ipynb`
- `CODES AND DATASETS/AIRBNB_FINAL.ipynb`, which contains cleaning, inference, and prediction work
- `Machine Learning Project.pdf`, the project presentation

The documented listing variables include Superhost status, number of reviews, rating categories, cancellation policy, instant-booking availability, Wi-Fi availability, number of guests, rooms, bathrooms, and other property features.

Before modeling, the notebook and presentation describe scaling concentrated variables, dropping null observations and properties without reviews, removing potentially uninformative or collinear variables, and encoding boolean and ordinal variables.

## 3. Models and Methods Used

The project separates inference from prediction:

- Ordinary least squares inference is used to estimate the general relationship between predictors and listing price.
- A train-test split is used to evaluate predictive performance.
- Models implemented in the Airbnb notebook include Linear Regression, Lasso, Elastic Net, Ridge, Decision Tree, Random Forest, and Gradient Boosting regressors.
- Model performance is evaluated with R-squared and error measures, including mean absolute error and mean squared error.
- Random Search and Grid Search are used for hyperparameter tuning.
- Cross-validation is used to assess generalization.

The presentation reports that Elastic Net was the better-performing linear model and that Random Forest provided the best non-linear results, while also noting potential overfitting and overfitting by Decision Trees.

## 4. Project Conclusions

The project concludes that machine-learning methods can identify factors associated with rental prices and develop models that predict listing prices. The strongest documented approaches are Elastic Net among the linear models and Random Forest among the non-linear models.

The presentation also identifies retraining as a strength: the model can be updated as new data becomes available. It identifies additional data as necessary to improve accuracy.

No specific final R-squared or MSE value is stated uniformly across the supplied presentation and code; therefore, this README does not add one that is not explicitly preserved in both sources.

## Running Locally

1. Install dependencies: `python -m pip install -r requirements.txt`
2. From this directory, verify the available data: `python prepare_data.py`
3. Open `CODES AND DATASETS/AIRBNB_FINAL.ipynb` for cleaning, inference, and prediction.

`CODES AND DATASETS/full_data.csv` is not part of the repository. `Booking.ipynb` contains the collection and merge workflow, and it must be restored or regenerated before cells that read `full_data.csv` can run. The existing Airbnb and Booking CSV files are sufficient for the separate modeling and auxiliary-location work documented in the project.
