**Introduction.**

The goal is to model wine quality based on physical and chemical properties, such as fixed acidity and density, using an OLS predictive model. We therefore have a prediction problem, and the goal is to follow the fundamentals and get the best possible results. For evaluation, we used mean absolute error because it is simple and easy to understand. Absolute values are used so that positive and negative errors do not cancel each other out.

You can find the data here → https://archive.ics.uci.edu/dataset/186/wine+quality. It includes two datasets, we used the white wine variant. It is also a good site for practice if you want to get started with machine learning.

**Data.**

We used 11 independent variables of type float, and our target variable was quality, which takes integer values from 0 to 10.

**Positive / Negative skewness / Histograms** 

We used simple histograms to explore the distributions of the variables before applying OLS. Visually, the values of most variables appear to cluster around their mean. In most cases, the mean is also close to the median, which may suggest a
symmetric distribution. 

\* For example, in a symmetric distribution with a mean of 10, a value has the same probability of falling between 8 and 10 as between 10 and 12.

**Preprocessing**

We checked for missing values and found none. It is important to understand why values are missing so we can choose the most effective way to handle the problem.

We used boxplots to visualize outliers and the IQR method to remove extreme ones. We decided to keep mild outliers because they provide information for our model and are more likely to appear in a real dataset. It is therefore important for the model to use this information when making predictions. The IQR method is also a good choice because it does not assume a specific distribution for a given variable.

**Model Evaluation / Benchmark model**
We used an OLS model. To better evaluate its performance, we used a simple mean prediction as a benchmark. Moreover, we used a simple loop with multiple random states to evaluate how well the model predicts our target variable across different train-test splits. This helps us check whether its performance depends on a particular split, as the model estimates its parameters on different training sets and is tested on unseen observations.

We also removed outliers only from the training set after the split, using only training data to identify them. We kept the test set unchanged because removing extreme observations from it could make the prediction task easier and give a misleading impression of the model’s performance.

**Results**

Average Percentage Removed from Train Set: 4.51 % 

Mean Absolute Error(Linear Regression): 0.59 

The model performed better than the benchmark model.

Std (Linear Regression): 0.01 

This is a positive result, as the model shows consistent performance across different train-test splits, using different training observations each time to predict unseen values of the target variable. This suggests that its performance is reasonably stable across these splits.

Mean Absolute Error(Mean): 0.66 

Std (Mean): 0.01 

overevaluation: 51.81 % 

Underestimation: 48.19 % 

The model overestimates slightly more often than it underestimates, suggesting a small tendency to predict values above the actual values.

**Limitations and Future Improvements**

* OLS assumptions: We did not formally check the OLS assumptions.

* Model choice: The target variable is discrete and ordered, so OLS may not be the best choice. A simple tree-based model could be tested to see whether it performs better.

* Validation: We used repeated random train-test splits. K-fold cross-validation could also be used to evaluate performance.

* Duplicates: We kept duplicate rows because, without an ID, we could not confirm whether they were repeated records or separate observations with identical values. Their presence in both training and test sets could make performance appear better.
