import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
df = pd.read_csv("FA-KES-Dataset.csv",encoding="latin1")


x = df["article_content"]

y = df["labels"]

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(x)

x_train,x_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = LogisticRegression(max_iter=1000)

model.fit(x_train,y_train)

y_pred = model.predict(x_test)

accuracy = accuracy_score(y_test,y_pred)

print(f"Model Accuracy: {accuracy*100:.2f}%")

print("\nEnter a news article: \n")
user_input = input("Article: ")

user_vector = vectorizer.transform([user_input])

prediction = model.predict(user_vector)

if prediction[0] == 1:
    print("\nPrediction: REAL NEWS")
else:
    print("\nPrediction: FAKE NEWS")

