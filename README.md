# Car Price Prediction - Machine Learning Project

This project is a machine learning application that predicts car prices based on various car features. It features an interactive web interface developed with Streamlit.

## 📋 About the Project

This application uses car data collected from **Ouedkniss.com**, one of Algeria's largest online marketplaces, to predict car prices based on user-input car specifications.

### 🎯 Project Objective
- Predict car selling prices using machine learning
- Provide a user-friendly interface
- Perform data analysis specific to the Algerian market

## 🚀 Features

- **Interactive Web Interface**: User-friendly interface developed with Streamlit
- **Machine Learning Model**: Model trained using Linear Regression algorithm
- **Comprehensive Data Analysis**: Model trained with 6,718 car records
- **Multiple Feature Support**: Brand, year, mileage, fuel type, transmission type, and more

## 📊 Dataset

- **Source**: Ouedkniss.com (Algeria's largest online marketplace)
- **Data Volume**: 6,718 car records
- **Features**: 
  - Car brand
  - Manufacturing year (1994-2024)
  - Mileage
  - Fuel type (Diesel, Petrol, LPG, CNG)
  - Seller type
  - Transmission type (Manual, Automatic)
  - Ownership status
  - Fuel consumption
  - Engine capacity
  - Maximum power
  - Number of seats

## 🛠️ Technologies

- **Python 3.x**
- **Streamlit**: Web interface
- **Pandas**: Data processing
- **NumPy**: Numerical computations
- **Scikit-learn**: Machine learning
- **Pickle**: Model saving/loading

## 📁 Project Structure

```
212802095/
├── app.py              # Main Streamlit application
├── algoritma.ipynb     # Machine learning algorithm and model training
├── veri.ipynb          # Data analysis and preprocessing
├── eniyi.pkl          # Trained machine learning model
├── Veri.csv           # Car dataset
├── SoheybCar.jpg      # Application image
├── Link.txt           # Project information and video link
└── README.md          # This file
```

## 🚀 Installation and Running

### Requirements
```bash
pip install streamlit pandas numpy scikit-learn
```

### Running the Application
```bash
streamlit run app.py
```

The application will run by default at `http://localhost:8501`.

## 💻 Usage

1. **Open the web interface** (streamlit run app.py)
2. **Enter car information** from the left sidebar:
   - Select brand
   - Select fuel type
   - Select seller type
   - Select transmission type
   - Select ownership status
3. **Adjust numerical values** in the main area:
   - Manufacturing year (1994-2024)
   - Mileage (11-200,000)
   - Fuel consumption (10-40 km/l)
   - Engine capacity (700-5000 cc)
   - Maximum power (0-200 hp)
   - Number of seats (5-10)
4. **Click "Tahmin Et" button**
5. **View result**: Estimated price will be displayed in Algerian Dinars (DA)

##  Model Details

- **Algorithm**: Linear Regression
- **Data Preprocessing**: 
  - Missing data cleaned
  - Duplicate records removed
  - Categorical variables converted to numerical values
- **Data Split**: 80% training, 20% testing
- **Model Performance**: High accuracy rate

##  Data Analysis Process

1. **Data Cleaning**: Null values and duplications removed
2. **Feature Engineering**: Categorical variables converted to numerical values
3. **Model Training**: Trained with Linear Regression algorithm
4. **Model Saving**: Saved in pickle format

##  Developer

- **Name**: Soheyb Boutadjine

##  Notes

- Model is saved in pickle (.pkl) format instead of joblib format
- Dataset was collected from Ouedkniss.com, one of Algeria's largest online marketplaces
- Price predictions are in Algerian Dinars (DA)

##  Future Improvements

- [ ] Experiment with more machine learning algorithms
- [ ] Add model performance metrics
- [ ] Data visualization features
- [ ] Show prediction confidence intervals
- [ ] Mobile-responsive interface improvements

##  License

This project is developed for educational purposes.

---

**Note**: This application provides estimated values. Actual car selling prices may vary depending on various factors.
