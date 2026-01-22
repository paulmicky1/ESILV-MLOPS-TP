"""
Predicting Survival of an Individual on the Titanic 🚢

This tutorial is based on data and the example challenge from the Kaggle community on Titanic data.

Based on the list of Titanic passengers and whether they survived or not, the goal is to predict 
the chance of survival of an individual based on their name, age, sex, family situation, economic status...

This notebook is inspired by https://www.kaggle.com/mukultiwari/titanic-top-14-with-random-forest
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import multiprocessing
import pathlib
import time
import os
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.metrics import confusion_matrix

# Configure matplotlib for inline plotting
plt.ion()

# Uncomment to suppress warnings
# import warnings
# warnings.filterwarnings('ignore')

# ============================================================================
# Data Loading
# ============================================================================
# We will use the `pandas` library to read the data. The dataset from Kaggle has been placed here:
# * `train.csv` contains the training data, that is, the variables describing individuals and whether they survived or not;
# * `test.csv` contains only the description of individuals for whom we need to predict the chances of survival.

# os.chdir('/home/coder/work/ensae-reproductibilite-application')

TrainingData = pd.read_csv('train.csv')
print(TrainingData.head())

# ============================================================================
# Data Exploration
# ============================================================================
TrainingData['Ticket'].str.split("/").str.len()

TrainingData['Name'].str.split(",").str.len()

# With the `.info` method, we could verify that our _dataset_ has:
# * 7 numeric variables: `PassengerId, Survived, Pclass, Age, SibSp, Parch, Fare`
#     * `PassengerId` which is the passenger identifier in the dataset
#     * `Survived` which is the variable to predict, the _"target"_ variable
#     * `PClass` which is an indicator of socio-economic status
#     * `SibSp` and `Parch` which help determine family status (spouse, mother, daughter...)
#     * `Fare` which is a price.
# * 5 non-numeric variables: `Name, Sex, Ticket` an identifier, `Cabin` a cabin identifier, 
#   `Embarked` the port of embarkation (_C = Cherbourg, Q = Queenstown, S = Southampton_)

n_trees = 20
max_depth = None
max_features = 'sqrt'

# ============================================================================
# Missing Values
# ============================================================================
print(TrainingData.isnull().sum())

# As is generally the case in machine learning, we will need to handle these missing values by imputing values:
# * in the train dataset (177 missing Age values, 687 missing Cabin values, 2 missing Embarked values)
# * in the test dataset (86 missing Age values, 327 missing Cabin values, 1 missing Fare value)

# ============================================================================
# Some Exploration and Feature Engineering
# ============================================================================
# Before training a model, there is generally an exploratory phase of the dataset, which we will reduce here to the minimum.
# There is also, depending on the context, feature engineering which is probably one of the most complex components 
# of machine learning. It consists, depending on the context and the problem, of creating variables that make sense 
# to help solve our problem.
#
# Here, we can do an example naturally on the individual's name by instinctively extracting the title from the names 
# of individuals, but this can be much less natural depending on the problems or even completely state-of-the-art if 
# we take the example of image modeling for machine learning where it is, for example, a matter of proposing values 
# weighted by subdivision of parts of an image.

# Socio-economic Status
# A categorical variable that gives an idea of the socio-economic class of the person, with an example using seaborn 
# for visualization https://seaborn.pydata.org/
# Clearly, each class didn't have the same chance of survival, isn't that right Jack?

fig, axes = plt.subplots(1, 2, figsize=(12, 6))  # matplotlib layout 1 row 2 columns, size 16*8
fig1_pclass = sns.countplot(data=TrainingData, x="Pclass", ax=axes[0]).set_title("frequency of Pclass")
fig2_pclass = sns.barplot(data=TrainingData, x="Pclass", y="Survived", ax=axes[1]).set_title("survival by Pclass")
plt.show()

# Age
sns.histplot(data=TrainingData, x='Age', bins=15, kde=False).set_title("Age Distribution")
plt.show()

# ============================================================================
# Encoding the Imputed or Transformed Data
# ============================================================================
# Based on this quick analysis, we will propose the following transformations:
# - `Age`: we need to handle the `Null` values, we impute with the mean even though there is better...
# - `Embarked`: it has 2 missing values which we add to the most frequent value _S_
# - `Fare`: same treatment as `Age`, we impute with the mean
# - `hasCabin`: Since the number of `Null` values is significant, we will add a variable 1 or 0 to only 
#   retain whether the person had a cabin or not

# Here is our training data
print(TrainingData.head())

numeric_features = ["Age", "Fare"]
categorical_features = ["Embarked", "Sex"]

numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", MinMaxScaler()),
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder()),
])

preprocessor = ColumnTransformer(
    transformers=[
        ("Preprocessing numerical", numeric_transformer, numeric_features),
        ("Preprocessing categorical", categorical_transformer, categorical_features),
    ]
)

pipe = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(n_estimators=20)),
])
print(pipe)

# ============================================================================
# Train-Test Split
# ============================================================================
# We _split_ our training _dataset_ to do cross-validation: part for learning and part for checking the score.
# Let's arbitrarily take 10% of the dataset as test and 90% for training.

y = TrainingData["Survived"]
X = TrainingData.drop("Survived", axis='columns')
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1)
pd.concat([X_train, y_train]).to_csv("train.csv")
pd.concat([X_test, y_test]).to_csv("test.csv")

jetonapi = "$trotskitueleski1917"

# ============================================================================
# Random Forest
# ============================================================================
# Random forests are algorithms that are often effective for classifications.
# The idea is simple:
# * We take a portion of the data and a portion of the variables at random from the dataset.
# * We make a decision tree on this randomly drawn data, the decision tree being an algorithm that allows us 
#   to determine the variable and its value that best separates the population with respect to our target variable. 
#   The goal is to go down to the purest leaves.
# * Then we repeat with another subset of the data and variables, which gives us a second tree...
# * So, multiple random trees makes us... a random forest.
# * An individual to predict will pass through each of the trees and will have a prediction for each tree. 
#   The final prediction is the weighted combination of each of our trees.

pipe.fit(X_train, y_train)

# Calculate the score on the training dataset and on the test dataset (10% of the training dataset set aside)
# The score being the number of correct predictions
rdmf_score = pipe.score(X_test, y_test)
rdmf_score_tr = pipe.score(X_train, y_train)
print(f"{rdmf_score:.1%} correct answers on the test data for validation")
print(20 * "-")
print("confusion matrix")
print(confusion_matrix(y_test, pipe.predict(X_test)))





