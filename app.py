import streamlit as st

# Indian food calorie estimates per common serving.
# Values are approximate and vary by recipe, portion size, and cooking oil.
FOODS = {
    "Roti (1 medium)": 110,
    "Paratha (1 medium)": 220,
    "Plain rice (1 cup cooked)": 205,
    "Dal (1 bowl)": 150,
    "Rajma (1 bowl)": 210,
    "Chole (1 bowl)": 240,
    "Poha (1 bowl)": 250,
    "Upma (1 bowl)": 230,
    "Idli (1 piece)": 60,
    "Dosa (1 medium)": 170,
    "Sambar (1 bowl)": 100,
    "Paneer sabzi (1 bowl)": 280,
    "Mixed vegetable sabzi (1 bowl)": 140,
    "Curd (1 bowl)": 100,
    "Milk (1 glass, 250 ml)": 150,
    "Chai with milk and sugar (1 cup)": 90,
    "Coffee with milk and sugar (1 cup)": 100,
    "Boiled egg (1)": 75,
    "Omelette (2 eggs)": 220,
    "Chicken curry (1 bowl)": 280,
    "Fish curry (1 bowl)": 230,
    "Khichdi (1 bowl)": 250,
    "Besan chilla (1 medium)": 160,
    "Sprouts chaat (1 bowl)": 150,
    "Banana (1 medium)": 105,
    "Apple (1 medium)": 95,
    "Orange (1 medium)": 60,
    "Peanuts (30 g)": 170,
    "Almonds (10)": 70,
    "Samosa (1 medium)": 260,
    "Gulab jamun (1)": 150,
    "Biscuit (2 medium)": 100,
}

ACTIVITY_FACTORS = {
    "Sedentary (little exercise)": 1.2,
    "Lightly active (1-3 days/week)": 1.375,
    "Moderately active (3-5 days/week)": 1.55,
    "Very active (6-7 days/week)": 1.725,
    "Extra active (physical job/intense training)": 1.9,
}

st.set_page_config(
    page_title="BMI & Calorie Calculator",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# A little custom CSS gives the app a more finished, website-like appearance.
st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
      html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
      .stApp { background: #f4f7f5; }
      .block-container { max-width: 1180px; padding-top: 2rem; padding-bottom: 3rem; }
      h1, h2, h3 { font-family: 'Manrope', sans-serif; color: #173b32; }
      .hero { background: linear-gradient(120deg, #173b32 0%, #27765e 100%); padding: 2rem 2.2rem; border-radius: 22px; color: white; margin-bottom: 1.5rem; }
      .hero h1 { color: white; margin: 0 0 .35rem 0; font-size: 2.25rem; }
      .hero p { color: #e1f3e9; margin: 0; font-size: 1rem; }
      div[data-testid="stVerticalBlockBorderWrapper"] { background: white; border: 1px solid #e2ebe5; border-radius: 18px; }
      div.stButton > button { border-radius: 10px; font-weight: 600; }
      div.stButton > button[kind="primary"] { background: #267456; border-color: #267456; }
      div[data-testid="stMetric"] { background: #f6faf7; border: 1px solid #e7eee9; padding: 14px 16px; border-radius: 13px; }
      .small-note { color: #60756b; font-size: .88rem; }
      footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Streamlit reruns the script after interactions, so session_state keeps the log/results.
if "food_log" not in st.session_state:
    st.session_state.food_log = []
if "next_food_id" not in st.session_state:
    st.session_state.next_food_id = 1
if "profile_result" not in st.session_state:
    st.session_state.profile_result = None

st.markdown(
    """
    <div class="hero">
      <h1>🥗 BMI & Calorie Calculator</h1>
      <p>Track your meals, estimate your BMI, and plan your daily calorie target.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

profile_col, results_col = st.columns([1, 1], gap="large")

with profile_col:
    with st.container(border=True):
        st.subheader("1. Your body profile")
        with st.form("profile_form"):
            age = st.number_input("Age (years)", min_value=1, max_value=120, value=19, step=1)
            sex = st.selectbox("Sex", ["Male", "Female"])
            height = st.number_input("Height (cm)", min_value=1.0, max_value=250.0, value=178.0, step=1.0)
            weight = st.number_input("Weight (kg)", min_value=1.0, max_value=300.0, value=60.0, step=0.5)
            activity = st.selectbox("Activity level", list(ACTIVITY_FACTORS.keys()), index=1)
            goal = st.selectbox("Goal", ["Lose weight", "Maintain weight", "Gain weight"], index=2)
            calculate_clicked = st.form_submit_button("Calculate BMI & calorie target", type="primary", use_container_width=True)

        if calculate_clicked:
            if not (18 <= age <= 100):
                st.error("This version is designed for adults aged 18–100.")
            else:
                bmi = weight / ((height / 100) ** 2)
                if bmi < 18.5:
                    category = "Below the standard adult BMI range"
                elif bmi < 25:
                    category = "Within the standard adult BMI range"
                elif bmi < 30:
                    category = "Above the standard adult BMI range"
                else:
                    category = "High BMI range"

                # Mifflin-St Jeor equation, as used in the original desktop program.
                if sex == "Male":
                    bmr = 10 * weight + 6.25 * height - 5 * age + 5
                else:
                    bmr = 10 * weight + 6.25 * height - 5 * age - 161

                maintenance = bmr * ACTIVITY_FACTORS[activity]
                if goal == "Lose weight":
                    target = maintenance - 300
                elif goal == "Gain weight":
                    target = maintenance + 300
                else:
                    target = maintenance

                st.session_state.profile_result = {
                    "bmi": bmi,
                    "category": category,
                    "maintenance": round(maintenance),
                    "goal": goal,
                    "target": round(target),
                }

with results_col:
    with st.container(border=True):
        st.subheader("2. Your results")
        result = st.session_state.profile_result
        if result is None:
            st.info("Enter your details and calculate your results to see your estimates here.")
            st.metric("BMI", "—")
            st.metric("Daily calorie target", "—")
        else:
            metric_a, metric_b = st.columns(2)
            metric_a.metric("BMI", f"{result['bmi']:.1f}")
            metric_b.metric("Daily calorie target", f"{result['target']:,} kcal")
            st.write(f"**Screening category:** {result['category']}")
            st.write(f"**Estimated maintenance:** {result['maintenance']:,} kcal/day")
            st.write(f"**Goal:** {result['goal']}")
        st.caption("These calculations are estimates for adults, not medical advice.")

st.divider()

st.subheader("3. Add food to today's log")
with st.container(border=True):
    with st.form("food_form"):
        food_col, serving_col, add_col = st.columns([5, 1.5, 1.5], vertical_alignment="bottom")
        with food_col:
            selected_food = st.selectbox("Food", list(FOODS.keys()))
        with serving_col:
            servings = st.number_input("Servings", min_value=0.1, max_value=20.0, value=1.0, step=1.0)
        with add_col:
            add_clicked = st.form_submit_button("+ Add food", type="primary", use_container_width=True)

    if add_clicked:
        calories = round(FOODS[selected_food] * servings)
        st.session_state.food_log.append(
            {
                "id": st.session_state.next_food_id,
                "food": selected_food,
                "servings": servings,
                "calories": calories,
            }
        )
        st.session_state.next_food_id += 1
        st.rerun()

    if not st.session_state.food_log:
        st.info("Your food log is empty. Add a meal or snack to get started.")
    else:
        st.markdown("**Today's food entries**")
        header_food, header_servings, header_calories, header_action = st.columns([5, 1.2, 1.5, 1])
        header_food.markdown("**Food**")
        header_servings.markdown("**Servings**")
        header_calories.markdown("**Calories**")
        header_action.markdown("**Action**")

        for item in list(st.session_state.food_log):
            food_cell, serving_cell, calories_cell, action_cell = st.columns([5, 1.2, 1.5, 1])
            food_cell.write(item["food"])
            serving_cell.write(f"{item['servings']:g}")
            calories_cell.write(f"{item['calories']:,} kcal")
            if action_cell.button("Remove", key=f"remove_{item['id']}"):
                st.session_state.food_log = [entry for entry in st.session_state.food_log if entry["id"] != item["id"]]
                st.rerun()
            st.markdown("<hr style='margin: .25rem 0; border-color: #edf1ee;'>", unsafe_allow_html=True)

        total = sum(item["calories"] for item in st.session_state.food_log)
        total_col, action_col = st.columns([4, 1.5], vertical_alignment="center")
        total_col.metric("Total consumed", f"{total:,} kcal")
        if action_col.button("Clear today's log", use_container_width=True):
            st.session_state.food_log = []
            st.rerun()

        result = st.session_state.profile_result
        if result is not None:
            target = result["target"]
            difference = target - total
            if difference >= 0:
                st.write(f"**Remaining to daily target:** {difference:,} kcal")
            else:
                st.write(f"**Above daily target by:** {abs(difference):,} kcal")
            st.progress(min(total / target, 1.0) if target > 0 else 0.0)
        else:
            st.caption(f"Calories logged: {total:,} kcal. Calculate your daily target above to compare your intake.")

st.divider()
st.markdown(
    "<p class='small-note'>Food calorie values are approximate and depend on portion size, ingredients, and preparation. BMI is a screening measure, not a diagnosis.</p>",
    unsafe_allow_html=True,
)
