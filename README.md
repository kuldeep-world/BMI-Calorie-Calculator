# 🥗 BMI & Calorie Calculator

A Python-based web application built using **Streamlit** that helps users calculate their Body Mass Index (BMI), estimate daily calorie requirements, and track calorie intake through a collection of commonly consumed Indian foods.

🌐 **Live Website:** [BMI & Calorie Calculator](https://bmicaloriecalculator.streamlit.app/)

## ✨ Features

- **BMI Calculator:** Calculates Body Mass Index using height and weight.
- **BMI Classification:** Displays the corresponding adult BMI screening category.
- **Daily Calorie Estimation:** Estimates Basal Metabolic Rate (BMR) and daily maintenance calories.
- **Activity Level Selection:** Supports five different physical activity levels.
- **Weight Goals:** Provides estimated calorie targets for weight loss, maintenance, and weight gain.
- **Indian Food Database:** Includes commonly consumed foods such as Roti, Dal, Rice, Poha, Idli, Paneer, and more.
- **Food Calorie Tracking:** Add food items, specify servings, and calculate total calorie consumption.
- **Daily Progress Tracking:** Compares logged calories against the estimated daily calorie target.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Streamlit** – Web application framework and user interface.
- **Pandas** – Data handling and tabular representation.
- **HTML & CSS** – Interface styling and customization.
- **Git & GitHub** – Version control and source code management.

## 🧮 Calculations Used

**1. Body Mass Index (BMI)**

BMI is calculated using:

`BMI = Weight (kg) / Height (m)²`

**2. Basal Metabolic Rate (BMR)**

The application uses the Mifflin-St Jeor equation:

- Male: `10W + 6.25H - 5A + 5`
- Female: `10W + 6.25H - 5A - 161`

Where:
- W = Weight in kilograms
- H = Height in centimetres
- A = Age in years

**3. Daily Calorie Requirement**

`Maintenance Calories = BMR × Activity Factor`

The application adjusts the estimated maintenance calories by 300 kcal according to the selected weight goal.

## 🚀 Run Locally

Follow these steps to run the project on your computer.

**1. Clone the repository**

```bash
git clone https://github.com/kuldeep-world/BMI-Calorie-Calculator.git
```

**2. Navigate to the project directory**

```bash
cd BMI-Calorie-Calculator
```

**3. Install the required dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
python -m streamlit run app.py
```

**5. Open the application**

The application will generally be available at:

`http://localhost:8501`

## 📁 Project Structure

```text
BMI-Calorie-Calculator/
│
├── app.py
├── requirements.txt
├── README.md
└── .devcontainer/
```

## 🔮 Future Scope

- User registration and authentication.
- Database integration for storing user profiles and meal history.
- Weekly and monthly nutrition reports.
- Visual charts for tracking calorie consumption.
- Expanded food database with more Indian and international dishes.
- Personalized nutrition recommendations.

## ⚠️ Disclaimer

BMI and calorie values provided by this application are estimates and should not be considered medical advice. Food calorie values may vary depending on ingredients, preparation methods, and serving sizes.

The application is designed for adults aged 18 years and above. Food logs are maintained within the current application session and are not permanently stored.

## 👨‍💻 Project Information

Developed as a college mini project using Python and Streamlit.

**Developed by:** Kuldeep Vishwakarma

---

⭐ If you find this project useful, consider giving the repository a star!
