
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Branch Prediction Simulator",
    page_icon="💻",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #0b1220;
    color: #f8fafc;
}

/* Main headings */
h1, h2, h3 {
    color: #67e8f9 !important;
}

/* General text */
p, li, label, span {
    color: #f1f5f9;
}

/* Input labels */
.stTextInput label,
.stSlider label {
    color: #67e8f9 !important;
    font-weight: 700 !important;
    font-size: 16px !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111c30;
}

section[data-testid="stSidebar"] * {
    color: #f8fafc;
}

/* Sidebar headings */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #67e8f9 !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #17263d;
    border: 1px solid #334b68;
    padding: 18px;
    border-radius: 12px;
}

/* Metric labels */
div[data-testid="stMetricLabel"] {
    color: #67e8f9 !important;
    font-weight: 700 !important;
    font-size: 16px !important;
}

/* Metric values */
div[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-weight: 800 !important;
}

/* Metric delta text */
div[data-testid="stMetricDelta"] {
    color: #86efac !important;
}

/* Containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #334b68 !important;
    border-radius: 12px;
}

/* Buttons */
.stButton > button {
    background-color: #0891b2;
    color: white !important;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #0e7490;
    color: white !important;
}

/* Input box */
.stTextInput input {
    background-color: #17263d !important;
    color: white !important;
    border: 1px solid #38bdf8 !important;
}

/* Data text */
.stMarkdown, .stCaption {
    color: #e2e8f0 !important;
}

/* Custom comparison bars */
.comparison-label {
    color: #f8fafc;
    font-weight: 700;
    font-size: 15px;
    margin-bottom: 7px;
}

.bar-background {
    width: 100%;
    background-color: #263449;
    border-radius: 10px;
    height: 18px;
    margin-bottom: 18px;
    overflow: hidden;
}

.accuracy-bar {
    height: 18px;
    background: linear-gradient(90deg, #0891b2, #67e8f9);
    border-radius: 10px;
}

.cycles-bar {
    height: 18px;
    background: linear-gradient(90deg, #16a34a, #86efac);
    border-radius: 10px;
}

.info-text {
    color: #cbd5e1;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("💻 Branch Prediction Simulator")

st.markdown("""
<p style="color:#cbd5e1; font-size:17px;">
An interactive simulation to understand how branch prediction
affects CPU performance.
</p>
""", unsafe_allow_html=True)

st.divider()


# --------------------------------------------------
# INPUT PROCESSING
# --------------------------------------------------

def process_input(sequence):

    outcomes = [
        item.strip().upper()
        for item in sequence.split(",")
        if item.strip()
    ]

    if not outcomes:
        raise ValueError("Please enter at least one branch outcome.")

    if any(item not in ["T", "N"] for item in outcomes):
        raise ValueError("Only T and N are allowed.")

    return outcomes


# --------------------------------------------------
# PREDICTION METHODS
# --------------------------------------------------

def always_taken(actual):

    return ["T"] * len(actual)


def always_not_taken(actual):

    return ["N"] * len(actual)


def one_bit_predictor(actual):

    # Initial prediction is Not Taken
    prediction = "N"

    predictions = []

    for outcome in actual:

        predictions.append(prediction)

        # Update prediction using actual outcome
        prediction = outcome

    return predictions


# --------------------------------------------------
# PERFORMANCE CALCULATION
# --------------------------------------------------

def calculate_performance(actual, predicted, penalty):

    correct = 0
    details = []

    for i in range(len(actual)):

        is_correct = actual[i] == predicted[i]

        if is_correct:
            correct += 1

        details.append({
            "Branch": i + 1,
            "Actual": actual[i],
            "Predicted": predicted[i],
            "Result": "Correct" if is_correct else "Incorrect"
        })

    total = len(actual)

    incorrect = total - correct

    accuracy = (correct / total) * 100

    misprediction = (incorrect / total) * 100

    # Simplified educational CPU cycle calculation
    cycles = total + (incorrect * penalty)

    return {
        "correct": correct,
        "incorrect": incorrect,
        "accuracy": accuracy,
        "misprediction": misprediction,
        "cycles": cycles,
        "details": details
    }


# --------------------------------------------------
# SIDEBAR SETTINGS
# --------------------------------------------------

st.sidebar.title("⚙️ Simulator Settings")

st.sidebar.markdown(
    "**Misprediction Penalty**",
)

penalty = st.sidebar.slider(
    "Penalty in CPU cycles",
    min_value=1,
    max_value=10,
    value=3
)

st.sidebar.markdown("---")

st.sidebar.markdown("### 🧠 Prediction Methods")

st.sidebar.markdown("""
**1. Always Taken**

Always predicts that the branch will be Taken.

**2. Always Not Taken**

Always predicts that the branch will be Not Taken.

**3. 1-Bit Predictor**

Uses the previous actual branch outcome
to predict the next branch.
""")

st.sidebar.markdown("---")

st.sidebar.markdown(
    "<p style='color:#67e8f9; font-weight:bold;'>"
    "T = Taken<br>N = Not Taken"
    "</p>",
    unsafe_allow_html=True
)


# --------------------------------------------------
# BRANCH SEQUENCE INPUT
# --------------------------------------------------

st.subheader("📝 Branch Sequence")

sequence = st.text_input(
    "Enter branch outcomes (T or N)",
    value="T, N, T, T, N, N, T, N"
)

st.markdown(
    "<p style='color:#67e8f9; font-weight:bold;'>"
    "Example: T, N, T, T, N, N, T, N"
    "</p>",
    unsafe_allow_html=True
)

st.markdown(
    f"""
    <p style="color:#67e8f9; font-weight:bold; font-size:16px;">
    Misprediction Penalty: {penalty} Cycles
    </p>
    """,
    unsafe_allow_html=True
)

run_simulation = st.button(
    "🚀 Run Simulation",
    use_container_width=True
)


# --------------------------------------------------
# RUN SIMULATION
# --------------------------------------------------

if run_simulation:

    try:

        actual = process_input(sequence)

        results = {}

        predictions = {
            "Always Taken": always_taken(actual),
            "Always Not Taken": always_not_taken(actual),
            "1-Bit Predictor": one_bit_predictor(actual)
        }

        for name, predicted in predictions.items():

            results[name] = calculate_performance(
                actual,
                predicted,
                penalty
            )

        st.session_state["results"] = results
        st.session_state["actual"] = actual
        st.session_state["penalty"] = penalty

    except ValueError as error:

        st.error(str(error))


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

if "results" in st.session_state:

    results = st.session_state["results"]
    actual = st.session_state["actual"]

    st.divider()

    st.subheader("📊 Simulation Overview")

    # Input information
    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            label="Total Branches",
            value=len(actual)
        )

    with col2:

        st.metric(
            label="Misprediction Penalty",
            value=f"{st.session_state['penalty']} Cycles"
        )

    st.markdown(
        f"""
        <p style="color:#67e8f9; font-weight:bold; font-size:16px;">
        Branch Sequence: {' → '.join(actual)}
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # --------------------------------------------------
    # INDIVIDUAL PREDICTOR RESULTS
    # --------------------------------------------------

    st.subheader("📈 Prediction Method Results")

    for name, result in results.items():

        with st.container(border=True):

            st.markdown(
                f"<h3 style='color:#67e8f9;'>{name}</h3>",
                unsafe_allow_html=True
            )

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                label="Correct",
                value=result["correct"]
            )

            c2.metric(
                label="Incorrect",
                value=result["incorrect"]
            )

            c3.metric(
                label="Accuracy",
                value=f"{result['accuracy']:.2f}%"
            )

            c4.metric(
                label="CPU Cycles",
                value=result["cycles"]
            )

            st.markdown(
                f"""
                <p style="color:#67e8f9; font-weight:bold;">
                Misprediction Rate: {result['misprediction']:.2f}%
                </p>
                """,
                unsafe_allow_html=True
            )

    st.divider()

    # --------------------------------------------------
    # ACCURACY COMPARISON - HTML/CSS ONLY
    # --------------------------------------------------

    st.subheader("📈 Prediction Accuracy Comparison")

    for name, result in results.items():

        accuracy = result["accuracy"]

        st.markdown(
            f"""
            <div class="comparison-label">
                {name} — {accuracy:.2f}%
            </div>

            <div class="bar-background">
                <div class="accuracy-bar"
                     style="width:{accuracy}%;">
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # --------------------------------------------------
    # CPU CYCLE COMPARISON - HTML/CSS ONLY
    # --------------------------------------------------

    st.subheader("⚡ CPU Cycle Comparison")

    max_cycles = max(
        result["cycles"] for result in results.values()
    )

    for name, result in results.items():

        cycles = result["cycles"]

        percentage = (cycles / max_cycles) * 100

        st.markdown(
            f"""
            <div class="comparison-label">
                {name} — {cycles} cycles
            </div>

            <div class="bar-background">
                <div class="cycles-bar"
                     style="width:{percentage}%;">
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        "Higher accuracy is better. Lower CPU cycle count "
        "indicates better estimated performance."
    )

    st.divider()

    # --------------------------------------------------
    # BEST PREDICTOR
    # --------------------------------------------------

    st.subheader("🏆 Best Prediction Method")

    best_accuracy = max(
        result["accuracy"] for result in results.values()
    )

    best_predictors = [
        name
        for name, result in results.items()
        if result["accuracy"] == best_accuracy
    ]

    st.success(
        f"Best accuracy: {', '.join(best_predictors)} "
        f"({best_accuracy:.2f}%)"
    )

    st.divider()

    # --------------------------------------------------
    # BRANCH-BY-BRANCH DETAILS
    # --------------------------------------------------

    st.subheader("🔍 Detailed Prediction Analysis")

    for name, result in results.items():

        with st.expander(f"View {name} Details"):

            st.markdown(
                f"**{name} — Branch-by-branch predictions**"
            )

            st.markdown(
                "| Branch | Actual | Predicted | Result |\n"
                "|---|---|---|---|"
            )

            for row in result["details"]:

                result_text = row["Result"]

                if result_text == "Correct":
                    display_result = "✅ Correct"
                else:
                    display_result = "❌ Incorrect"

                st.markdown(
                    f"| {row['Branch']} "
                    f"| {row['Actual']} "
                    f"| {row['Predicted']} "
                    f"| {display_result} |"
                )

    st.divider()

    # --------------------------------------------------
    # FORMULA AND EXPLANATION
    # --------------------------------------------------

    st.subheader("📚 Understanding the Calculations")

    st.markdown("""
    **1. Prediction Accuracy**

    Accuracy = (Correct Predictions / Total Branches) × 100

    **2. Misprediction Rate**

    Misprediction Rate = (Incorrect Predictions / Total Branches) × 100

    **3. Simplified CPU Cycle Calculation**

    CPU Cycles = Total Branches + (Incorrect Predictions × Penalty)

    **Important:** This project uses a simplified educational
    calculation to demonstrate the effect of branch
    mispredictions. It is not a complete model of real CPU
    pipeline timing.
    """)

else:

    st.info(
        "Enter a branch sequence and click Run Simulation "
        "to view the results."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#94a3b8;">
        Branch Prediction Simulator | Computer Organization
        and Architecture Project
    </div>
    """,
    unsafe_allow_html=True
)
