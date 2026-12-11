import pandas as pd

import numpy as np

import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression

from sklearn.metrics import mean_absolute_error

import statistics

# Import Data Set.
df = pd.read_csv(r"C:\Users\User\Desktop\interview_ready\wine+quality\winequality-white.csv", sep = ";")

# Data Integrity Check.
print()

print(df.head(),"\n")

df.info()

print()

print(df.describe(), "\n")

# Missing values.
print(df.isnull().sum(), "\n")

# Duplicates(No id).
print(f"Rows that Appear more than Once: {df.duplicated().sum()}", "\n")

# Data Distribution Visualization.
def histograms(x,y): # Histograms.
    for i in range (0, len(x)): 
        if x[i] != "quality": 
            fig, ax = plt.subplots()
            plt.hist(y.iloc[:,i], bins = 50, color = "g")
            plt.ylabel("frequency")
            plt.title(x.values[i])
            plt.tight_layout()
            plt.show()

histograms(df.columns,df)       

quality_frequency = df["quality"].value_counts().sort_index()

fig, ax = plt.subplots()
plt.bar(quality_frequency.index, quality_frequency.tolist(), color = "b") # Bar chart.
plt.title("quality")
plt.ylabel("frequency")
plt.tight_layout()
plt.show()

# Outliers Visualization.
medianprops = dict(color = "red")

def boxplots(x,y): # Boxplots.
    for i in range (0, len(x)): 
        if x[i] != "quality": 
            fig, ax = plt.subplots()
            plt.boxplot(y.iloc[:,i], medianprops = medianprops)
            plt.title(x.values[i])
            plt.tight_layout()
            plt.show()

boxplots(df.columns,df)

# Applie the predictive model(OLS) to the dataset / Dealing with Outliers / Benchmark model / Model evaluation.
y = df["quality"]
X = df.drop(columns = ["quality"])

print(y,"\n")
print(X,"\n")

scores_linear_regression = []

scores_mean = []

percentage_of_sample_removed = []

overvaluation = 0

underevaluation = 0

for i in range(0,50):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.30, random_state = i)

    outliers_set = set()

    for column in X_train.columns:
        Q_1, Q_3 = np.percentile(X_train[column], [25, 75])
        IQR = Q_3 - Q_1
        Lower_bound = Q_1 - 3 * IQR
        Upper_bound = Q_3 + 3 * IQR
        outliers = X_train.loc[(X_train[column] < Lower_bound) | (X_train[column] > Upper_bound)]
        outliers_set.update(outliers.index)

    percentage_of_sample_removed.append((len(outliers_set) / len(X_train.index)) * 100)

    X_train = X_train.drop(outliers_set) 

    y_train = y_train.drop(outliers_set)

    regressor = LinearRegression().fit(X_train, y_train)

    y_pred = regressor.predict(X_test)

    error = y_pred - y_test

    for observation in error:
        if observation > 0:
            overvaluation += 1
        if observation < 0:
            underevaluation += 1
    
    scores_linear_regression.append(mean_absolute_error(y_test, y_pred))

    quality_mean = np.mean(y_train)

    total_abs_diff = 0

    for j in y_test:
        abs_diff = abs(quality_mean - j)
        total_abs_diff += abs_diff
    scores_mean.append(total_abs_diff/len(y_test))

print(f"Average Percentage Removed from Train Set: {(sum(percentage_of_sample_removed) / len(percentage_of_sample_removed)):.2f} %", "\n")

print(f"Mean Absolute Error(Linear Regression): {sum(scores_linear_regression)/len(scores_linear_regression):.2f}", "\n")

print(f"Std (Linear Regression): {statistics.stdev(scores_linear_regression):.2f}", "\n")

print(f"Mean Absolute Error(Mean): {sum(scores_mean)/len(scores_mean):.2f}", "\n")

print(f"Std (Mean): {statistics.stdev(scores_mean):.2f}", "\n")

print(f"overevaluation: {(overvaluation / (len(y_test) * (i + 1))) * 100:.2f} %", "\n")

print(f"Underestimation: {(underevaluation / (len(y_test) * (i + 1))) * 100:.2f} %", "\n")
