import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.preprocessing import StandardScaler

# Step 1: Handle Missing Values (Impute with Mean)
median_markdown1 = final_df['MarkDown1'].median()
median_markdown2 = final_df['MarkDown2'].median()
median_markdown3 = final_df['MarkDown3'].median()
median_markdown4 = final_df['MarkDown4'].median()
median_markdown5 = final_df['MarkDown5'].median()

final_df['MarkDown1'].fillna(median_markdown1, inplace=True)
final_df['MarkDown2'].fillna(median_markdown2, inplace=True)
final_df['MarkDown3'].fillna(median_markdown3, inplace=True)
final_df['MarkDown4'].fillna(median_markdown4, inplace=True)
final_df['MarkDown5'].fillna(median_markdown5, inplace=True)

final_df.isnull().sum()

"""###**Visualization of Markdowns after handling missing values**"""

# Define the features for which you want to create violin plots
features = ['MarkDown1', 'MarkDown2', 'MarkDown3', 'MarkDown4', 'MarkDown5']

# Calculate the number of rows and columns needed
num_features = len(features)
num_rows = num_features // 2
num_cols = 2 if num_features % 2 == 0 else 3  # Adjust for odd number of features

# Set up subplots
fig, axes = plt.subplots(nrows=num_rows, ncols=num_cols, figsize=(15, 10))

# Flatten the axes array if needed
if num_rows > 1:
    axes = axes.flatten()

# Iterate over each feature and create a kde plot on its respective subplot
for i, feature in enumerate(features):
    sns.kdeplot(data=final_df, x=feature, ax=axes[i])
    axes[i].set_title(f'KDE Plot of {feature}')
    axes[i].set_xlabel(feature)

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()

# Calculate the number of rows and columns needed
num_features = len(features)
num_rows = num_features // 2
num_cols = 2 if num_features % 2 == 0 else 3  # Adjust for odd number of features

# Set up subplots
fig, axes = plt.subplots(nrows=num_rows, ncols=num_cols, figsize=(15, 10))

# Flatten the axes array if needed
if num_rows > 1:
    axes = axes.flatten()

# Iterate over each feature and create a histogram plot on its respective subplot
for i, feature in enumerate(features):
    sns.histplot(data=final_df, x=feature,kde=True, ax=axes[i])
    axes[i].set_title(f'Histogram Plot of {feature}')
    axes[i].set_xlabel(feature)

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()

# Define the features for which you want to create violin plots
features = ['MarkDown1', 'MarkDown2', 'MarkDown3', 'MarkDown4', 'MarkDown5']

# Calculate the number of rows and columns needed
num_features = len(features)
num_rows = num_features // 2
num_cols = 2 if num_features % 2 == 0 else 3  # Adjust for odd number of features

# Set up subplots
fig, axes = plt.subplots(nrows=num_rows, ncols=num_cols, figsize=(15, 10))

# Flatten the axes array if needed
if num_rows > 1:
    axes = axes.flatten()

# Iterate over each feature and create a violin plot on its respective subplot
for i, feature in enumerate(features):
    sns.violinplot(data=final_df, x=feature, ax=axes[i])
    axes[i].set_title(f'Violin Plot of {feature}')
    axes[i].set_xlabel(feature)

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()

"""###**Step 2:-Normalize Sales Data: Apply one of the normalization techniques discussed earlier to bring all sales data on a consistent scale**.

To handle anomalous data points is to transform them. This involves changing the values of the data points so that they fall within a normal range. There are a number of data transformation techniques that can be used, such as:

Scaling: This involves rescaling the data so that it has a mean of 0 and a standard deviation of 1. This can be helpful for normalizing the data and making it easier to interpret.
"""

# Step 2: Normalize Sales Data (Standardization)
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

# Reshape the column to a 2D array and apply min-max scaling
final_df['Weekly_Sales_normalized'] = scaler.fit_transform(final_df['Weekly_Sales'].values.reshape(-1, 1))

"""### **Step-3:-** **Square root Transformation to handle skewness**

Handling Skewed Data Distributions

Skewed data distributions are those that are not normally distributed. This means that the data is not evenly distributed around the mean. Instead, there is a long tail of data points that are much larger or smaller than the mean. This can make it difficult to analyze the data and identify patterns.

Log transformation is a data transformation technique that can be used to handle skewed data distributions. It works by taking the logarithm of the data. This has the effect of compressing the large values and stretching out the small values. This can help to normalize the data distribution and make it easier to analyze.
"""

final_df['Sales_sqrt'] = final_df['Weekly_Sales_normalized'].apply(lambda x: x ** 0.5)

final_df.head(2)

final_df.isnull().sum()

from scipy.stats import skew

# Calculate skewness of a column 'data_column'
skewness = skew(final_df['Sales_sqrt'])
print("Skewness:", skewness)

# Calculate the number of rows and columns needed
features=['Weekly_Sales','Weekly_Sales_normalized','Sales_sqrt']
num_features = len(features)
num_rows = num_features // 2
num_cols = 2 if num_features % 2 == 0 else 3  # Adjust for odd number of features

# Set up subplots
fig, axes = plt.subplots(nrows=num_rows, ncols=num_cols, figsize=(10, 10))

# Flatten the axes array if needed
if num_rows > 1:
    axes = axes.flatten()

# Iterate over each feature and create a histogram plot on its respective subplot
for i, feature in enumerate(features):
    sns.histplot(data=final_df, x=feature,kde=True, ax=axes[i])
    axes[i].set_title(f'Histogram Plot of {feature}')
    axes[i].set_xlabel(feature)

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()

import numpy as np
import matplotlib.pyplot as plt

# Create a sample dataset


# Plot the distribution of the data
plt.hist(final_df['Weekly_Sales'])
plt.xlabel("Value")
plt.ylabel("Number of data points")
plt.title("Distribution of skewed data")
plt.show()
