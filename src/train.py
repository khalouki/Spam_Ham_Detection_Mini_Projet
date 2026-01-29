import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from preprocessing import preprocess_text

# ========== LOAD DATA ==========
df = pd.read_csv("../data/spam_ham.csv")
df["text_clean"] = df["text"].apply(preprocess_text)

X = df["text_clean"]
y = df["label"].values

# ========== SPLIT ==========
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ========== TF-IDF (CHAR N-GRAMS) ==========
tfidf = TfidfVectorizer(
    analyzer="char", # Analyse au niveau des caractères
    ngram_range=(3, 5), # Trigrammes à pentagrammes
    min_df=2, # Min 2 documents
    max_df=0.95 # Max 95% des documents
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# ========== MODEL ==========
model = LogisticRegression(                       
    max_iter=1000,                            
    class_weight="balanced"                    
)                                             
model.fit(X_train_tfidf, y_train)

# ========== EVALUATION ==========
y_prob = model.predict_proba(X_test_tfidf)[:, 1]
threshold = 0.4
y_pred = (y_prob >= threshold).astype(int)         

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("=== TEST RESULTS ===")
print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1-score : {f1:.4f}")

# ========== SAVE ==========
with open("../models/spam_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("../models/tfidf_vectorizer.pkl", "wb") as f:
    pickle.dump(tfidf, f)

metrics = {
    "accuracy": round(accuracy, 2),
    "precision": round(precision, 2),
    "recall": round(recall, 2),
    "f1_score": round(f1, 2),
    "threshold": round(threshold, 2)
}

with open("../models/model_metrics.pkl", "wb") as f:
    pickle.dump(metrics, f)

print("✅ Model & artifacts saved.")



# 1. Chargement et prétraitement
df = pd.read_csv("data/spam_ham.csv")
df["text_clean"] = df["text"].apply(preprocess_text)

# 2. Division train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Vectorisation TF-IDF
tfidf = TfidfVectorizer(analyzer="char", ngram_range=(3, 5))
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# 4. Entraînement du modèle
model = LogisticRegression(max_iter=1000, class_weight="balanced")                 
model.fit(X_train_tfidf, y_train)                                                 

