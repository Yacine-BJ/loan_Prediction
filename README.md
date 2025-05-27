#### Project: Predicting the Number of Loans a Person Has Using Machine Learning
This project aims to predict the number of loans a person has based on demographic and financial attributes such as age, income, gender, marital status, number of kids, number of credit cards, payment methods, mortgage status, and store card ownership. The process begins with **Exploratory Data Analysis (EDA)** to understand the data distribution, detect outliers, and identify correlations between features. Next, in the **data preprocessing** phase, missing values are handled, categorical variables are encoded, and numerical features are standardized to ensure optimal model performance. The dataset is then split into training and testing sets to build and evaluate two machine learning models: **K-Nearest Neighbors (KNN)** and **Decision Tree Classifier**. KNN, a distance-based algorithm, predicts based on similarity to the nearest neighbors, while the Decision Tree model captures complex patterns by splitting data based on feature importance. Both models are evaluated using accuracy, precision, recall, and F1-score to determine their predictive performance. Further improvements, such as hyperparameter tuning and class balancing, can enhance accuracy. Ultimately, this model provides financial institutions with valuable insights into customer loan behavior, potentially aiding in risk assessment and loan approval decisions.
##### Understanding the Dataset
The dataset contains the following features:

###### AGE: The age of the individual.
###### INCOME: The income level of the individual.
###### GENDER: The gender of the individual (e.g., Male = 1, Female = 0).
###### MARITAL: Marital status (e.g., Single, Married, Divorced).
###### NUMKIDS: Number of children.
###### NUMCARDS: Number of credit cards.
###### HOWPAID: Payment method (e.g., cash, credit card).
###### MORTGAGE: Whether the individual has a mortgage (0: No, 1: Yes).
###### STORECAR: Whether the person has a store credit card (0: No, 1: Yes).
###### LOANS : The number of loans a Person has.