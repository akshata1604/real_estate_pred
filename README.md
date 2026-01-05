# 🏠 Real Estate Price Prediction

## 📌 Project Overview
This project aims to predict real estate property prices based on various features such as location, size, number of bedrooms, bathrooms, and other relevant attributes. Accurate price estimation helps buyers, sellers, and real estate companies make informed decisions.

The project demonstrates an **end-to-end machine learning workflow** including data preprocessing, feature engineering, model training, evaluation, and a simple user interface using Streamlit.

---

## 🎯 Problem Statement
Real estate prices vary significantly based on multiple factors. Manual estimation is often inaccurate and subjective.  
This project uses machine learning regression models to predict property prices objectively from historical data.

---

## 🗂 Dataset
- Source: Public real estate dataset (Kaggle / open-source)
- Size: Medium-scale tabular dataset
- Features include:
  - Location
  - Area (sq ft)
  - Number of bedrooms
  - Number of bathrooms
  - Property type
  - Availability status

---

## ⚙️ Approach
1. Data cleaning and preprocessing  
2. Handling missing values  
3. Encoding categorical features  
4. Feature scaling  
5. Model training and evaluation  
6. Streamlit-based UI for predictions  

---

## 🤖 Models Used
- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor  

The final model was selected based on performance metrics and generalization capability.

---

## 📊 Evaluation Metrics
- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

---

## 🖥️ Streamlit Application
A simple Streamlit app was created to allow users to input property details and get predicted prices instantly.

> **Note on Deployment:**  
> Live deployment on free hosting platforms was not feasible due to Python and library version constraints.  
> In a production environment, this would typically be handled using Docker or cloud infrastructure.

---

## 📁 Project Structure
