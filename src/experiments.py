# src/experiments.py

from src.split import time_based_split
from src.model import train_and_evaluate

def experiment_with_leakage(df):
    X = df[['sales_today', 'sales_next_day']]  # ❌ leakage feature
    y = df['target_increase_next_day']

    X_train, X_test, y_train, y_test = time_based_split(X, y)

    acc = train_and_evaluate(X_train, X_test, y_train, y_test)

    print("Accuracy WITH leakage:", acc)


def experiment_without_leakage(df):
    X = df[['sales_today']]  # ✅ correct feature
    y = df['target_increase_next_day']

    X_train, X_test, y_train, y_test = time_based_split(X, y)

    acc = train_and_evaluate(X_train, X_test, y_train, y_test)

    print("Accuracy WITHOUT leakage:", acc)