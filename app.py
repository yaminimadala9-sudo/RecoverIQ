import streamlit as st
import pandas as pd
from datetime import datetime

from src.app_functions import predict_recovery
from src.history import initialize_history, save_prediction, get_history
from src.report_generator import generate_report
from src.recommendations import generate_recommendations
# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="RecoverIQ",
    page_icon="🔄",
    layout="wide"
)


# =========================================================
# INITIALIZE
# =========================================================

initialize_history()


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 700;
}

.subtitle {
    font-size: 20px;
    color: #666666;
}

div[data-testid="stMetric"] {
    border: 1px solid #dddddd;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">🔄 RecoverIQ</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Recovery Intelligence System'
    '</div>',
    unsafe_allow_html=True
)

st.write(
    "Analyze recovery-related factors and generate "
    "AI-based recovery insights."
)

st.divider()


# =========================================================
# LOAD HISTORY
# =========================================================

history = get_history()


# =========================================================
# TOP STATUS CARDS
# =========================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "System Status",
        "🟢 Active"
    )

with col2:
    st.metric(
        "AI Model",
        "🤖 Ready"
    )

with col3:
    st.metric(
        "Predictions",
        len(history)
    )

with col4:

    if not history.empty:
        average_score = history["recovery_score"].mean()

        st.metric(
            "Avg Recovery Score",
            f"{average_score:.1f}/100"
        )

    else:
        st.metric(
            "Avg Recovery Score",
            "N/A"
        )


st.divider()


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🔄 RecoverIQ")

st.sidebar.caption(
    "AI-Powered Recovery Intelligence"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "📊 Recovery Analysis",
        "📜 Prediction History",
        "📈 Analytics"
    ]
)


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.header("🏠 RecoverIQ Dashboard")

    st.info(
        "Welcome to RecoverIQ. "
        "Use Recovery Analysis to evaluate recovery risk."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🤖 AI Capabilities")

        st.write("• Recovery Risk Prediction")
        st.write("• Recovery Score Calculation")
        st.write("• Prediction Confidence")
        st.write("• Historical Tracking")
        st.write("• Automated Reports")
        st.write("• Recovery Analytics")
        st.write("• Data Export")

    with col2:

        st.subheader("📌 Input Parameters")

        st.write("• Age")
        st.write("• Recovery Duration")
        st.write("• Activity Level")
        st.write("• Sleep Hours")
        st.write("• Stress Level")

    st.divider()

    st.subheader("⚙️ System Information")

    info1, info2, info3 = st.columns(3)

    with info1:
        st.info(
            "🤖 Machine Learning\n\n"
            "Random Forest classifier"
        )

    with info2:
        st.info(
            "💾 Data Management\n\n"
            "SQLite prediction history"
        )

    with info3:
        st.info(
            "📊 Analytics\n\n"
            "Recovery score tracking"
        )

    st.success(
        "RecoverIQ system is ready for analysis."
    )


# =========================================================
# RECOVERY ANALYSIS
# =========================================================

elif page == "📊 Recovery Analysis":

    st.header("📊 Recovery Analysis")

    st.write(
        "Enter the required information below "
        "to generate an AI-based recovery assessment."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            value=25
        )

        recovery_days = st.number_input(
            "Recovery Days",
            min_value=1,
            max_value=365,
            value=14
        )

        activity_level = st.slider(
            "Activity Level",
            min_value=0,
            max_value=100,
            value=70
        )

    with col2:

        sleep_hours = st.slider(
            "Sleep Hours",
            min_value=0.0,
            max_value=24.0,
            value=7.0,
            step=0.5
        )

        stress_level = st.slider(
            "Stress Level",
            min_value=0,
            max_value=100,
            value=30
        )

    st.divider()

    if st.button(
        "🔍 Analyze Recovery",
        type="primary",
        use_container_width=True
    ):

        try:

            # =================================================
            # AI PREDICTION
            # =================================================

            result = predict_recovery(
                age,
                recovery_days,
                activity_level,
                sleep_hours,
                stress_level
            )

            risk = result["risk"]
            confidence = result["confidence"]
            recovery_score = result["recovery_score"]


            # =================================================
            # SAVE PREDICTION
            # =================================================

            save_prediction(
                age,
                recovery_days,
                activity_level,
                sleep_hours,
                stress_level,
                risk,
                confidence,
                recovery_score
            )


            # =================================================
            # SUCCESS MESSAGE
            # =================================================

            st.success(
                "Recovery analysis completed successfully!"
            )

            st.divider()


            # =================================================
                       # AI RESULT
            # =================================================

            st.subheader("🤖 AI Analysis Result")

            r1, r2, r3 = st.columns(3)

            with r1:

                st.metric(
                    "Risk Level",
                    risk
                )

            with r2:

                st.metric(
                    "AI Confidence",
                    f"{confidence:.1f}%"
                )

            with r3:

                st.metric(
                    "Recovery Score",
                    f"{recovery_score}/100"
                )

            st.divider()

            # =================================================
            # RECOMMENDATIONS
            # =================================================

            st.subheader(
                "💡 Personalized Recovery Recommendations"
            )

            recommendations = generate_recommendations(
                risk,
                recovery_score,
                sleep_hours,
                activity_level,
                stress_level
            )

            for recommendation in recommendations:

                st.write(recommendation)
            # =================================================
            # REPORT
            # =================================================

            st.divider()

            st.subheader("📄 Recovery Report")

            report = generate_report(
                age,
                recovery_days,
                activity_level,
                sleep_hours,
                stress_level,
                risk,
                confidence,
                recovery_score
            )

            st.text_area(
                "Generated Report",
                report,
                height=300
            )

        except Exception as e:

            st.error(
                f"Analysis Error: {e}"
            )


            # =================================================
            # DOWNLOAD REPORT
            # =================================================

            st.download_button(
                label="📥 Download Recovery Report",
                data=report,
                file_name="RecoverIQ_Recovery_Report.txt",
                mime="text/plain",
                use_container_width=True
            )


        except Exception as e:

            st.error(
                f"Analysis Error: {e}"
            )


# =========================================================
# PREDICTION HISTORY
# =========================================================

elif page == "📜 Prediction History":

    st.header("📜 Prediction History")

    history = get_history()

    if history.empty:

        st.info(
            "No predictions available yet."
        )

    else:

        st.dataframe(
            history,
            use_container_width=True
        )


        # =================================================
        # CSV DOWNLOAD
        # =================================================

        st.divider()

        st.subheader(
            "📥 Export Prediction History"
        )

        csv_data = history.to_csv(
            index=False
        )

        st.download_button(
            label="📥 Download Prediction History CSV",
            data=csv_data,
            file_name="RecoverIQ_Prediction_History.csv",
            mime="text/csv",
            use_container_width=True
        )
        # =========================================================
# ANALYTICS
# =========================================================

elif page == "📈 Analytics":

    st.header("📈 Recovery Analytics")

    history = get_history()

    if history.empty:

        st.info(
            "No prediction data available yet. "
            "Perform some recovery analyses first."
        )

    else:

        # -------------------------------------------------
        # SUMMARY METRICS
        # -------------------------------------------------

        total_predictions = len(history)

        average_score = history["recovery_score"].mean()

        average_confidence = history["confidence"].mean()

        high_risk_count = (
            history["risk"]
            .astype(str)
            .str.contains("High", case=False, na=False)
            .sum()
        )

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric(
                "Total Predictions",
                total_predictions
            )

        with c2:
            st.metric(
                "Average Recovery Score",
                f"{average_score:.1f}/100"
            )

        with c3:
            st.metric(
                "Average AI Confidence",
                f"{average_confidence:.1f}%"
            )

        with c4:
            st.metric(
                "High Risk Cases",
                high_risk_count
            )

        st.divider()

        # -------------------------------------------------
        # RECOVERY SCORE CHART
        # -------------------------------------------------

        st.subheader("📊 Recovery Score Trend")

        chart_data = history[
            ["timestamp", "recovery_score"]
        ].copy()

        chart_data["timestamp"] = pd.to_datetime(
            chart_data["timestamp"]
        )

        chart_data = chart_data.set_index(
            "timestamp"
        )

        st.line_chart(
            chart_data,
            use_container_width=True
        )

        st.divider()

        # -------------------------------------------------
        # RISK DISTRIBUTION
        # -------------------------------------------------

        st.subheader("⚠️ Risk Distribution")

        risk_counts = (
            history["risk"]
            .value_counts()
            .rename_axis("Risk Level")
            .reset_index(name="Count")
        )

        st.bar_chart(
            risk_counts.set_index("Risk Level")
        )

        st.divider()

        # -------------------------------------------------
        # INPUT ANALYTICS
        # -------------------------------------------------

        st.subheader("🧠 Recovery Factor Analysis")

        factor_data = pd.DataFrame({
            "Factor": [
                "Activity Level",
                "Sleep Hours",
                "Stress Level"
            ],
            "Average": [
                history["activity_level"].mean(),
                history["sleep_hours"].mean(),
                history["stress_level"].mean()
            ]
        })

        st.dataframe(
            factor_data,
            use_container_width=True,
            hide_index=True
        )

        st.success(
            "Analytics generated successfully."
        )


# =========================================================
# HISTORY
# =========================================================

        # =================================================
        # SCORE HISTORY
        # =================================================

        st.divider()

        st.subheader(
            "📊 Recovery Score History"
        )

        if "recovery_score" in history.columns:

            chart_data = history[
                ["timestamp", "recovery_score"]
            ].copy()

            chart_data["timestamp"] = pd.to_datetime(
                chart_data["timestamp"]
            )

            chart_data = chart_data.set_index(
                "timestamp"
            )

            st.line_chart(
                chart_data
            )


# =========================================================
# ANALYTICS
# =========================================================

elif page == "📈 Analytics":

    st.header("📈 RecoverIQ Analytics")

    history = get_history()

    if history.empty:

        st.info(
            "Run some recovery predictions first "
            "to generate analytics."
        )

    else:

        # =================================================
        # CALCULATE ANALYTICS
        # =================================================

        total_predictions = len(history)

        high_risk_count = (
            history["risk"]
            .astype(str)
            .str.contains(
                "High",
                case=False
            )
            .sum()
        )

        low_risk_count = (
            history["risk"]
            .astype(str)
            .str.contains(
                "Low",
                case=False
            )
            .sum()
        )

        average_score = history[
            "recovery_score"
        ].mean()

        average_confidence = history[
            "confidence"
        ].mean()


        # =================================================
        # SUMMARY CARDS
        # =================================================

        a1, a2, a3, a4 = st.columns(4)

        with a1:

            st.metric(
                "Total Predictions",
                total_predictions
            )

        with a2:

            st.metric(
                "High Risk",
                high_risk_count
            )

        with a3:

            st.metric(
                "Low Risk",
                low_risk_count
            )

        with a4:

            st.metric(
                "Avg Confidence",
                f"{average_confidence:.1f}%"
            )


        st.divider()


        # =================================================
        # RISK DISTRIBUTION
        # =================================================

        st.subheader(
            "⚠️ Risk Distribution"
        )

        risk_counts = history[
            "risk"
        ].value_counts()

        st.bar_chart(
            risk_counts
        )


        st.divider()


        # =================================================
        # RECOVERY SCORE TREND
        # =================================================

        st.subheader(
            "📈 Recovery Score Trend"
        )

        score_chart = history[
            ["timestamp", "recovery_score"]
        ].copy()

        score_chart["timestamp"] = pd.to_datetime(
            score_chart["timestamp"]
        )

        score_chart = score_chart.set_index(
            "timestamp"
        )

        st.line_chart(
            score_chart
        )


        st.divider()


        # =================================================
        # INPUT DATA
        # =================================================

        st.subheader(
            "📊 Recovery Input Analysis"
        )

        input_columns = [
            "age",
            "recovery_days",
            "activity_level",
            "sleep_hours",
            "stress_level"
        ]

        input_data = history[
            input_columns
        ]

        st.dataframe(
            input_data,
            use_container_width=True
        )


        # =================================================
        # ANALYTICS DOWNLOAD
        # =================================================

        st.divider()

        analytics_csv = history.to_csv(
            index=False
        )

        st.download_button(
            label="📊 Download Analytics Data",
            data=analytics_csv,
            file_name="RecoverIQ_Analytics.csv",
            mime="text/csv",
            use_container_width=True
        )


        # =================================================
        # AVERAGE INPUT VALUES
        # =================================================

        st.divider()

        st.subheader(
            "📌 Average Input Values"
        )

        average_inputs = input_data.mean()

        st.bar_chart(
            average_inputs
        )


        # =================================================
        # ANALYTICS SUMMARY
        # =================================================

        st.divider()

        st.subheader(
            "🧠 AI Analytics Summary"
        )

        st.write(
            f"Total predictions analyzed: "
            f"**{total_predictions}**"
        )

        st.write(
            f"High-risk predictions: "
            f"**{high_risk_count}**"
        )

        st.write(
            f"Low-risk predictions: "
            f"**{low_risk_count}**"
        )

        st.write(
            f"Average recovery score: "
            f"**{average_score:.1f}/100**"
        )

        st.write(
            f"Average AI confidence: "
            f"**{average_confidence:.1f}%**"
        )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "RecoverIQ | AI-Powered Recovery Intelligence System"
)