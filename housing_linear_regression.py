

#Descriptive Statistics on Selected Variables

import sys
print(sys.version)


#Importing necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split

#Loading dataset into a Pandas dataframe and reading the first 15 rows
df = pd.read_csv("D600 Task 1, 2 and 3 Dataset Housing Information.csv")

df.head(15)   
  

#Getting additional information on dataset
df.info()


#Calculating the descriptive statistics for selected quantitative variables
quan_cols = df[['SquareFootage',
                'BackyardSpace',
                'CrimeRate',
                'AgeOfHome',
                'PropertyTaxRate',
                'NumBedrooms',
                'NumBathrooms',
                'DistanceToCityCenter',
                'PreviousSalePrice']]

quan_stats = quan_cols.describe()
quan_stats.loc['range'] = quan_stats.loc['max'] - quan_stats.loc['min']
quan_stats.loc['variance'] = quan_cols.var()
quan_stats = quan_stats.round(2)

quan_stats

   

#Calculating the descriptive statistics for LocalAmenities variable

freq = df['LocalAmenities'].value_counts()
rel_freq = df['LocalAmenities'].value_counts(normalize = True)

amen_summary = pd.DataFrame({
    "count": df['LocalAmenities'].count(),
    "frequency": freq,
    "relat_frequency":rel_freq.round(2),
    "percent": (rel_freq * 100).round(2)})

amen_summary = amen_summary.sort_index()
amen_summary



#Calculating descriptive statistics for Garage variable

freq = df['Garage'].value_counts()
rel_freq = df['Garage'].value_counts(normalize = True)

gar_summary = pd.DataFrame({
    "count": df['Garage'].count(),
    "frequency": freq,
    "relat_frequency": rel_freq.round(2),
    "percent": (rel_freq * 100).round(2)})

#Sorting in descending order
gar_summary = gar_summary.sort_values(['frequency'], ascending = False)
gar_summary



#Univariate Visualizations

#Univariate visualization of a histogram for the Price variable (dependent)
def add_title_and_labels(title:str, xlabel: str, ylabel: int):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

plt.figure(figsize = (7, 5))
ax = sns.histplot(data = df, x = 'Price', bins = 40)
ax.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Distribution of Property Price',
    xlabel = 'Price',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a histogram for SquareFootage variable

plt.figure(figsize = (7, 5))
sns.histplot(data = df, x = 'SquareFootage', bins = 60)

add_title_and_labels(
    title = 'Distribution of Square Footage',
    xlabel = 'Square Footage',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a boxplot for BackyardSpace variable

sns.boxplot(y = df['BackyardSpace'])

add_title_and_labels(
    title = 'Property Backyard Spaces',
    xlabel = 'Backyard Space',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a boxplot for CrimeRate variable

sns.boxplot( y = df['CrimeRate'])

add_title_and_labels(
    title = 'Distribution of Crime Rate',
    xlabel = 'Crime Rate',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a histogram for AgeOfHome variable

plt.figure(figsize = (7, 5))
sns.histplot(data = df, x = 'AgeOfHome', color = 'tab:red')

add_title_and_labels(
    title = 'Distribution of Property Ages',
    xlabel = 'Property Ages (Years)',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a bar chart for localAmenities variable

plt.figure(figsize = (7, 5))
sns.countplot(data = df, x = 'LocalAmenities', color = 'tab:blue')

add_title_and_labels(
    title = "Local Amenities Ratings",
    xlabel = 'Ratings',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a histogram for PropertyTaxRate variable

plt.figure(figsize = (7, 5))
sns.histplot(data = df, x = 'PropertyTaxRate')

add_title_and_labels(
    title = 'Distribution of Property Tax Rates',
    xlabel = 'Property Tax Rates',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a bar chart for Garage variable

plt.figure(figsize = (6, 3))
sns.countplot(data = df, x = 'Garage', color = 'tab:green')

add_title_and_labels(
    title = 'Properties With Garage vs. No Garage',
    xlabel = 'Garage vs. No Garage',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a boxplot for NumBedrooms variable

plt.figure(figsize = (7, 5))
sns.boxplot(df['NumBedrooms'])

add_title_and_labels(
    title = 'Distribution of Number of Property Bedrooms',
    xlabel = 'Number of Bedrooms',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a boxplot for NumBathrooms variable

plt.figure(figsize = (7, 5))
sns.boxplot(df['NumBathrooms'])

add_title_and_labels(
    title = 'Distribution of Number of Property Bathrooms',
    xlabel = 'Number of Bathrooms',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a histogram for DistanceToCityCenter variable

plt.figure(figsize = (7, 5))
sns.histplot(data = df, x = 'DistanceToCityCenter', bins = 50)

add_title_and_labels(
    title = 'Distribution of Distances to City Center',
    xlabel = 'Distances',
    ylabel = 'Count')

plt.show()


#Univariate visualization of a histogram for PreviousSalePrice variable

plt.figure(figsize = (6, 3))
ay = sns.histplot(data = df, x = 'PreviousSalePrice', bins = 50)

ay.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Distribution of Previous Sale Prices',
    xlabel = 'Previous Sale Prices',
    ylabel = 'Count')

plt.show()


#Bivariate Visualizations

#Bivariate visualization of a scatterplot (Price vs. SquareFootage)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'SquareFootage', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Property Square Footage',
    xlabel = 'Property Price',
    ylabel = 'Propery Square Footage')

plt.show()


#Bivariate visualization of a scatterplot (Price vs. Backyard Space)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'BackyardSpace', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Property Backyard Space',
    xlabel = 'Property Price',
    ylabel = 'Propery Backyard Space')

plt.show()


#Bivariate visualization of a scatterplot (Price vs. CrimeRate)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'CrimeRate', color = 'tab:red', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Location Crime Rate',
    xlabel = 'Property Price',
    ylabel = 'Crime Rate')

plt.show()


#Bivariate visualization of a scatterplot (Price vs. AgeOfHome)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'AgeOfHome', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Age of Property',
    xlabel = 'Property Price',
    ylabel = 'Age of Property')

plt.show()


#Bivariate visualuation of a boxplot (LocalAmenities vs. Price)
plt.figure(figsize = (6, 3))
sns.boxplot(data = df, x = 'LocalAmenities', y = 'Price', color = 'tab:blue')

plt.ticklabel_format(axis = 'y', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Distribution of Price by Local Amenities Ratings',
    xlabel = 'Local Amenities Ratings',
    ylabel = 'Property Price')

plt.show()


#Bivariate visualization of a scatterplot (PropertyTaxRate vs Price)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'PropertyTaxRate', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Property Tax Rate',
    xlabel = 'Property Price',
    ylabel = 'Property Tax Rate')

plt.show()


#Bivariate visualuation of a boxplot (Garage vs. Price)
plt.figure(figsize = (6, 3))
sns.boxplot(data = df, x = 'Garage', y = 'Price', color = 'tab:blue')

plt.ticklabel_format(axis = 'y', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price of Properties with Garage vs. No Garage',
    xlabel = 'Garage vs. No Garage',
    ylabel = 'Property Price')

plt.show()


#Bivariate visualization of a scatterplot (NumBedrooms vs Price)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'NumBedrooms', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Number of Bedrooms',
    xlabel = 'Property Price',
    ylabel = 'Number of Bedrooms')

plt.show()


#Bivariate visualization of a scatterplot (NumBathrooms vs Price)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'NumBathrooms', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Number of Bathrooms',
    xlabel = 'Property Price',
    ylabel = 'Number of Bathrooms')

plt.show()


#Bivariate visualization of a scatterplot (DistanceToCityCenter vs Price)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'DistanceToCityCenter', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Distance to City Center',
    xlabel = 'Property Price',
    ylabel = 'Distance')

plt.show()


#Bivariate visualization of a scatterplot (PreviousSalePrice vs Price)

plt.figure(figsize = (6, 3))
plt.scatter(data = df, x = 'Price', y = 'PreviousSalePrice', s = 10, alpha = 0.25);

plt.ticklabel_format(axis = 'x', style = 'plain', useOffset = False)
plt.ticklabel_format(axis = 'y', style = 'plain', useOffset = False)

add_title_and_labels(
    title = 'Property Price vs. Previous Sale Price',
    xlabel = 'Property Price',
    ylabel = 'Previous Sale Price')

plt.show()


#Preparing Data for Modeling

#Creating a cleaned copy of the dataset
clean_df = df.copy()

#Missing Values

#Inspecting the data for missing values
clean_df.isnull().sum()

 

#Outliers

#Inspecting for any outliers in the dataset using the IQR method
num_cols = clean_df.select_dtypes(include = 'number').columns

outliers = pd.DataFrame(index = df.index)

for col in num_cols:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
        
    outliers[col] = (clean_df[col] < lower) | (clean_df[col] > upper)
        
outliers_row = clean_df[outliers.any(axis = 1)]
outliers_row.head(10)



#Identifying the variables that have outliers
outliers_col = outliers.sum().sort_values(ascending = True)
outliers_col[outliers_col > 0]

 

#Fixing the outliers in the identified variables that contain outliers by imputing the mean
cols = [
    "CrimeRate",
    "EmploymentRate",
    "BackyardSpace",
    "SquareFootage",
    "PropertyTaxRate",
    "DistanceToCityCenter",
    "AgeOfHome",
    "TransportAccess",
    "SchoolRating",
    "RenovationQualityRate",
    "PreviousSalePrice",
    "Price",
    "Windows",
    "Floors"]
bounds = {}

for c in cols:
    q1, q3 = df[c].quantile([0.25, 0.75])
    iqr = q3 - q1
    bounds[c] = (q1 - 1.5 * iqr, q3 + 1.5 * iqr)
        
    lower, upper = bounds[c]
    clean_df.loc[~clean_df[c].between(lower, upper), c] = (clean_df.loc[clean_df[c]
        .between(lower, upper), c].mean())


#Verifying to see if there are any remaining outliers in the dataset
for c in cols:
    lower, upper = bounds[c]
    print(f"{c}: remaining outliers = {(~clean_df[c].between(lower, upper)).sum()}")



#Encoding Categorical Variables

#One-hot encoding on Garage variable
clean_df = pd.get_dummies(
    clean_df,
    columns = ['Garage', 'Fireplace', 'HouseColor'],
    prefix = ['Garage', 'Fireplace', 'HouseColor'],
    drop_first = True,
    dtype = int)

#Inspecting the dataframe for encoded variable (Garage)
clean_df.head(10)


#Fixing the negative values by using the absolute value
clean_df[num_cols] = clean_df[num_cols].abs()

new_neg_val = clean_df[(clean_df[num_cols] < 0).any(axis=1)]
new_neg_val


#Dropping variables to only keep variables identified 
drop_cols = [
    'ID',
    'SchoolRating',
    'EmploymentRate',
    'RenovationQualityRate',
    'TransportAccess',
    'Floors',
    'Windows',
    'IsLuxury',
    'TransportAccess',
    'RenovationQualityRate',
    'Fireplace_Yes',
    'HouseColor_Blue',
    'HouseColor_Green',
    'HouseColor_White',
    'HouseColor_Red',
    'HouseColor_Yellow']

clean_df = clean_df.drop(columns = drop_cols, errors = 'ignore')


#Inspecting final dataset
clean_df.info()

#Saving cleaned dataset into a new CSV file
clean_df.to_csv('Housing_Information_Dataset_Clean.csv', index = False, encoding = 'utf-8')

#Splitting the Data

#splitting the data to training and test
train_df, test_df = train_test_split(clean_df, test_size = 0.20, random_state = 1)

print('Training Dataset : ', train_df.shape)
print('Testing Dataset : ', test_df.shape)



#Saving split data into two CSV files
train_df.to_csv('Housing_Training_Dataset.csv', index = False, encoding = 'utf-8')
test_df.to_csv('Housing_Testing_Dataset.csv', index = False, encoding = 'utf-8')

#Multiple Linear Regression


 #Importing the necessary libraries
import statsmodels.api as sm
from dmba import backward_elimination

#Setting Price as the outcome (dependent variable) and separating from predictors
outcome = 'Price'
predictors = ['SquareFootage',
                'BackyardSpace',
                'CrimeRate',
                'AgeOfHome',
                'LocalAmenities',
                'PropertyTaxRate',
                'Garage_Yes',
                'NumBedrooms',
                'NumBathrooms',
                'DistanceToCityCenter',
                'PreviousSalePrice']

X_train = train_df[predictors]
Y_train = train_df[outcome]

X_test = test_df[predictors]
Y_test = test_df[outcome]

#Adding constant and running OLS
X_train_cons = sm.add_constant(X_train, has_constant = 'add')
X_test_cons = sm.add_constant(X_test, has_constant = 'add')

ols_housing = sm.OLS(Y_train, X_train_cons).fit()
print(ols_housing.summary())

 

#Optimizing the Multiple Linear Regression Model

#Using Backward Elimination Method
def backward_elimination(X, Y, alpha = 0.05, verbose = True):
    var = list(X.columns)
    while True:
        X_const = sm.add_constant(X[var], has_constant = 'add')
        model = sm.OLS(Y, X_const).fit()
        pval = model.pvalues.drop('const', errors = 'ignore')
        worst_p = pval.max()
        worst_var = pval.idxmax()
        if worst_p <= alpha:
            return model, var
        var.remove(worst_var)

final_model, final_vars = backward_elimination(X_train, Y_train, alpha = 0.05, verbose = True)

print("Final selected predictors:", final_vars)



#Demonstrating optimized model summary
print(final_model.summary())



#Running the Prediction on Test Dataset Based on RMSE

from sklearn.metrics import mean_squared_error
X_test_opt = X_test[final_vars]

#Adding a constant
X_test_const = sm.add_constant(X_test_opt, has_constant = 'add')

#Predicting Price on the test dataset
price_pred = final_model.predict(X_test_const)

#Computing RMSE
rmse = np.sqrt(mean_squared_error(Y_test, price_pred))

print("Final Predictors Used From Optimized Model:", final_vars)
print(f"RMSE: {rmse:,.2f}")

  

rmse_percent_of_mean = rmse / Y_test.mean() * 100
rmse_percent_of_median = rmse / Y_test.median() * 100

print(f"RMSE as % of mean Price: {rmse_percent_of_mean:.1f}%")
print(f"RMSE as % of median Price: {rmse_percent_of_median:.1f}%")



#Assumptions Verification

##Multicollinearity Assumption

from patsy import dmatrices
from statsmodels.stats.outliers_influence import variance_inflation_factor

#Creating design matrices
form = 'Price ~ ' + ' + '.join(final_vars)
y, X = dmatrices(form, data = train_df, return_type = 'dataframe')

#Calculating VIF for each predictor variable
vif = pd.DataFrame()
vif['Variable'] = X.columns
vif['VIF'] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]

vif.sort_values(['VIF'], ascending = False)



##Normality Assumption

#Creating a histogram to visualize the distributions of the residuals (checking normality assumption)
residuals = final_model.resid
sns.histplot(residuals)
plt.xlabel('Residuals')

plt.show()


#Creating a Q-Q plot
sm.qqplot(residuals, line = 's')
plt.show()
