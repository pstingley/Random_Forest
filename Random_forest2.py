# Random_forest.py
# Ref: https://www.youtube.com/watch?v=_QuGM_FW9eo

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Load the dataset with appropriate encoding
df = pd.read_csv('500hits.csv', encoding='latin1')

# Drop unnecessary columns
df = df.drop(columns=['PLAYER', 'CS'])

# Split features and target variable
X = df.iloc[:, 0:13]
y = df.iloc[:, 13]

# Train-test split with corrected function and variables
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=17, test_size=0.2)

# Initialize the RandomForestClassifier and fit the model
rf = RandomForestClassifier()
rf.fit(X_train, y_train)

# Predict on the test set
y_pred = rf.predict(X_test)

# Print the model's accuracy
print(rf.score(X_test, y_test))

# Print the classification report
print(classification_report(y_test, y_pred))

features = pd.DataFrame(rf.feature_importances_, index = X.columns)
print(features.head(15))

# Hyper parameters

rf2 = RandomForestClassifier(n_estimators = 1000,
                             criterion = 'entropy',
                             min_samples_split = 10,
                             max_depth = 14,
                             random_state = 42
)

rf2.fit(X_train, y_train)

rf2.score(X_test, y_test)

y_pred2 = rf2.predict(X_test)

print(classification_report(y_test, y_pred2))


