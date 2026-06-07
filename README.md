# Fake News Detector

## About

I built this project to understand how Machine Learning can be used to classify news articles as **Fake** or **Real**. Instead of working with numerical data, this project uses text data, making it a good introduction to Natural Language Processing (NLP).

The model is trained on a Kaggle dataset and allows the user to enter a news article to predict whether it is likely to be fake or real.

---

## Technologies Used

* Python
* Pandas
* Scikit-learn
* TF-IDF Vectorizer
* Logistic Regression

---

## Features

* Loads a real-world dataset from a CSV file
* Converts text into numerical features using TF-IDF
* Splits the dataset into training and testing sets
* Trains a Machine Learning model
* Calculates the model accuracy
* Allows the user to enter a news article for prediction

---

## Machine Learning Workflow

```
News Articles
        ↓
Load Dataset
        ↓
Extract Features (X) and Target (y)
        ↓
TF-IDF Vectorization
        ↓
Train-Test Split
        ↓
Logistic Regression Model
        ↓
Prediction
        ↓
Model Accuracy
```

---

## Dataset

Input Feature:

* Article Content

Target:

* 0 = Fake News
* 1 = Real News

---

## What I Learned

While building this project, I learned:

* How to work with a real Kaggle dataset
* The difference between structured data and text data
* How TF-IDF converts text into numbers
* Why Machine Learning models require numerical input
* How to split data into training and testing sets
* How to evaluate a text classification model using accuracy

---

## Future Improvements

Some improvements I plan to make in future versions are:

* Use both the article title and content for prediction
* Compare multiple Machine Learning algorithms
* Improve preprocessing of the text
* Increase the prediction accuracy
* Build a simple web interface for easier use

---

## How to Run

1. Install the required libraries:

```
pip install pandas scikit-learn
```

2. Run the program:

```
python main.py
```

3. Enter a news article when prompted, and the model will predict whether it is likely to be fake or real.

##Author
-Adithya Prasad
