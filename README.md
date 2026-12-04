# Housing Prices: Multiple Linear Regression Analysis
Analysis featuring a multiple linear regression model to predict property an neighborhood factors affecting housing prices

## Business Question
What property and neighborhood features considerably predict current property prices?

## Primary Objective
The objective of this analysis is to create a multiple linear regression model to distinguish and predict key factors in property values, thereby helping determine which properties and neighborhood characteristics influence property prices significantly. This can aid relevant organizations understand what primarily drives housing prices and support strategies for marketing and pricing.

## Analysis Workflow
1. Variable Identification: The dependent variable is the Price variable, as it will be a continuous, numerical outcome for the multiple linear regression model. The independent variables selected to answer the business question are: Square Footage, NumBedrooms, NumBathrooms, BackyardSpace, Garage, AgeOfHome, CrimeRate, DistanceToCityCenter, Local Amenities, PropertyTaxRate, and PreviousSalePrice. These independent variables allow for both property characteristics and location factors to be taken into account.
2. Exploratory Data Analysis: Descriptive statistics for the quantitative and qualitative variables were explored. Univariate visualizations of each variable were displayed, as well as bivariate visualizations that include the dependent variable (Price).
3. Data Inspection: The dataset was inspected for data quality issues, including missing values and possible outliers. The categorical variables, including Garage, Fireplace, and HouseColor, were encoded using the One-hot encoding method.
4. Data Split & Model Training: The cleaned dataset was split 80/20, with 80% of the dataset being assigned to the training dataset and 20% being assigned to the test dataset. The multiple linear regression model was fit using Ordinary Least Squares (OLS) in statsmodel. Using the training dataset, I added the constant, and the OLS model was trained on the training set to estimate the regression coefficients.
5. Optimization: The multiple regression model was optimized using the backwards elimination method.
6. Assumptions Check: Two assumptions were verified during this analysis. I checked for multicollinearity in this analysis by calculating the Variance Inflation Factors (VIFs) for each predictor in the optimized model. Another assumption I have checked for is that of the normality assumption. I used a histogram to inspect the distribution of the residuals and a Q-Q plot. Documentation of the assumptions check is found in the .py file located in this repository.

## Findings and Recommendations
The image below demonstrates the summary of the initial model that includes metrics such as the R-squared, adjusted R-squared, F-statistics, and probability F-statistics:

<img width="230" height="79" alt="image" src="https://github.com/user-attachments/assets/0b016447-7793-4a7e-a2d2-8e81e22f4ac6" />

The image below demonstrates the summary of the optimized model that includes metrics such as R-squared, adjusted R-squared, F-statistics, and probability F-statistics:

<img width="392" height="114" alt="image" src="https://github.com/user-attachments/assets/bb8251d9-8136-443d-a576-5edeb3935705" />

The calculated Root Mean Squared Error (RMSE) is 84,708.28, using the following variables that were identified as the final predictors used from the optimized model: SquareFootage, NumBedrooms, NumBathrooms, DistanceToCityCenter, and PreviousSalePrice:

<img width="461" height="149" alt="image" src="https://github.com/user-attachments/assets/55f2d8e6-8e14-4001-858f-e396165f4212" />

The adjusted R-squared from the optimized model is 0.636, signifying that the model explains about 63.6% of the variance in the Price variable after taking into account the number of predictors. The optimized model yielded an RMSE value of 84,708.28, indicating that the predicted property prices commonly differed by approximately $84,708.28 from the actual prices on the test set. Overall, while the model explains a substantial portion of the variation in price, the RMSE indicates that its predictions may still vary by roughly 30% of a typical property value (e.g., 28.5% of the mean, 29.8% of the median), suggesting that the model has moderate predictive accuracy. This can also mean that some homes may have larger deviations from their predicted prices. Therefore, a practical recommendation can involve the model being utilized appropriately in identifying trends within property prices in a broader aspect and identifying the direction and/or magnitude of the impact of certain property characteristics rather than predicting very precise price estimates.

## Data Source
The original dataset was provided by Western Governors University for this analysis as part of its course material. Therefore, this repository does not contain the dataset file, but rather the .py file containing the Python code to run and document this analysis.
