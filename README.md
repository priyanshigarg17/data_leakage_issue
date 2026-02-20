### 📈 Time-Series Data Leakage Demonstration
🚀 Overview

This project demonstrates how data leakage occurs in time-series machine learning and how to properly prevent it using chronological splitting.

The goal is to show why random train-test splitting is incorrect for temporal data and how it leads to unrealistic model performance.

#### 🧠 Problem Statement

In time-series prediction problems, future data should not be available during training.

However, if future-dependent features are accidentally included, the model indirectly sees the answer. This results in:

Artificially high accuracy

Look-ahead bias

Poor real-world generalization

This project intentionally introduces leakage and then fixes it to demonstrate the difference in performance.

📊 Dataset Description

The dataset contains synthetic daily sales data with the following fields:

Date of observation

Current day sales

Next day sales (future information)

Target variable indicating whether next day's sales increased

The target variable is derived using the next day's sales. If the next day's sales are used as a feature during training, it creates data leakage.

### ❌ Experiment 1 — With Leakage

In this experiment, future sales information is included as a feature.

Result:

Very high accuracy

Unrealistic model performance

Reason:
The model has indirect access to the correct answer.

### ✅ Experiment 2 — Without Leakage

In this experiment, only present-day information is used.

Result:

More realistic accuracy

Proper evaluation of model capability

Reason:
The model is trained only on past data and tested on future data.

### 🔄 Why Random Splitting is Wrong for Time-Series

In traditional machine learning problems, data points are independent and can be randomly shuffled.

However, in time-series data:

Order matters

Future depends on past

Shuffling breaks temporal logic

Random splitting may cause the model to train on future data and test on past data, which introduces look-ahead bias.

The correct approach is chronological splitting:

Train on past data

Test on future data

This mimics real-world forecasting.

### 📌 Key Learnings

Time-series data must preserve chronological order.

Future-dependent features must be excluded from training.

Random train-test splitting causes leakage in temporal datasets.

Proper validation strategy is critical for reliable ML systems.

### 💼 Skills Demonstrated

Data Leakage Identification

Time-Series Validation Strategy

Modular ML Project Design

Practical ML Experimentation

### 🏁 Conclusion

This project highlights the importance of correct validation techniques in time-series machine learning and demonstrates how improper data handling can falsely inflate model performance.
