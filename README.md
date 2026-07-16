# Mall Customer Segmentation
## InternId:CITS6520
## 📌 Project Overview

The **Mall Customer Segmentation** project uses the **K-Means Clustering** algorithm to group customers based on their purchasing behavior. It helps businesses understand different customer segments and create personalized marketing strategies.

Unlike classification projects, this project uses **Unsupervised Machine Learning**, where the model discovers patterns without predefined target labels.

---

## 🚀 Features

* Data preprocessing and cleaning
* Gender encoding
* Feature scaling using StandardScaler
* Customer segmentation using K-Means Clustering
* Elbow Method to determine the optimal number of clusters
* Customer segmentation visualization
* Interactive Streamlit web application
* Model persistence using Joblib

---

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* Scikit-learn
* Joblib
* Streamlit

---

## 📂 Project Structure

```text
Mall_Customer_Segmentation/
│
├── Mall_Customers.csv
├── main.py
├── app.py
├── requirements.txt
├── model.pkl
├── scaler.pkl
├── output1.png
├── output2.png
├── output3.png
├── output4.png
├── output5.png
└── README.md
```

---

## 📊 Dataset

This project uses the **Mall Customers Dataset**, which contains customer demographic and spending information.

Dataset Link:

https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python

---

## 🎯 Problem Statement

The objective is to divide mall customers into different groups based on:

* Gender
* Age
* Annual Income
* Spending Score

Customer segmentation helps businesses:

* Understand customer behavior
* Improve targeted marketing
* Increase customer satisfaction
* Offer personalized promotions

---

## 📋 Input Features

* Gender
* Age
* Annual Income (k$)
* Spending Score (1–100)

---

## 🤖 Machine Learning Algorithm

* K-Means Clustering

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/shivasai123aitha/Mall-Customer.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python main.py
```

This generates:

* model.pkl
* scaler.pkl
* output1.png
* output2.png


---

## ▶️ Run the Streamlit Application

```bash
python -m streamlit run app.py
```

---

## 📈 Model Information

* Algorithm: K-Means Clustering
* Learning Type: Unsupervised Learning
* Number of Clusters: 5
* Feature Scaling: StandardScaler



## 📸 Sample Prediction

### Example 1

| Feature        |  Value |
| -------------- | -----: |
| Gender         | Female |
| Age            |     25 |
| Annual Income  |     80 |
| Spending Score |     90 |

**Prediction**

```
Customer belongs to Cluster 0
```

---

### Example 2

| Feature        | Value |
| -------------- | ----: |
| Gender         |  Male |
| Age            |    45 |
| Annual Income  |    85 |
| Spending Score |    20 |

**Prediction**

```
Customer belongs to Cluster 2
```

---

## 💡 Applications

* Customer Segmentation
* Personalized Marketing
* Product Recommendation
* Customer Behavior Analysis
* Business Intelligence
* Retail Analytics

---

## 📚 Learning Outcomes

Through this project, you will learn:

* Data preprocessing
* Feature scaling
* K-Means Clustering
* Elbow Method
* Data visualization
* Unsupervised Machine Learning
* Streamlit deployment

---

## 🔮 Future Improvements

* Automatically determine the optimal number of clusters.
* Add interactive cluster visualizations.
* Deploy the application on Streamlit Community Cloud.
* Use PCA for dimensionality reduction and visualization.
* Display cluster statistics and customer insights.

---


