import gradio as gr
import pickle
import numpy as np

# Load trained pipeline
model = pickle.load(open("heart_model.pkl","rb"))

# Prediction function - PRESERVED EXACTLY
def predict(
    male, age, education, smoker, cigs,
    bpmeds, stroke, hyper, diabetes,
    chol, sysbp, diabp, bmi, heartrate, glucose
):
    
    # Convert text inputs to numeric
    male = 1 if male == "Male" else 0
    smoker = 1 if smoker == "Yes" else 0
    bpmeds = 1 if bpmeds == "Yes" else 0
    stroke = 1 if stroke == "Yes" else 0
    hyper = 1 if hyper == "Yes" else 0
    diabetes = 1 if diabetes == "Yes" else 0

    data = np.array([[male, age, education, smoker, cigs,
                      bpmeds, stroke, hyper, diabetes,
                      chol, sysbp, diabp, bmi, heartrate, glucose]])

    prob = model.predict_proba(data)[0][1]
    risk_percent = round(prob * 100, 2)

    if prob > 0.5:
        # High Risk Result
        result = f"""
# ❤️ RISK ASSESSMENT

## {risk_percent}%

## 🔴 HIGH RISK

**Estimated probability of coronary heart disease**

---

### Risk Indicator
{"█" * int(risk_percent / 5)}{"░" * (20 - int(risk_percent / 5))} {risk_percent}%
"""
    else:
        # Low Risk Result
        result = f"""
# ❤️ RISK ASSESSMENT

## {risk_percent}%

## 🟢 LOW RISK

**Estimated probability of coronary heart disease**

---

### Risk Indicator
{"█" * int(risk_percent / 5)}{"░" * (20 - int(risk_percent / 5))} {risk_percent}%
"""

    return result


# Custom CSS for better styling
custom_css = """
.gradio-container {
    max-width: 1200px !important;
    margin: auto !important;
}

#predict-button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    font-size: 18px !important;
    font-weight: bold !important;
    padding: 12px 24px !important;
    border-radius: 8px !important;
    border: none !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
}

#predict-button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4) !important;
}

.section-header {
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    padding: 16px;
    border-radius: 8px;
    margin: 16px 0;
    border-left: 4px solid #667eea;
}

.info-card {
    background: #f8f9fa;
    padding: 16px;
    border-radius: 8px;
    margin: 8px 0;
    border: 1px solid #e9ecef;
}
"""

# UI Layout
with gr.Blocks() as demo:
    
    # Professional Header
    gr.Markdown(
        """
        <div style="text-align: center; padding: 20px;">
            <h1 style="font-size: 48px; margin-bottom: 10px;">❤️ Coronary Heart Disease Risk Predictor</h1>
            <h3 style="color: #666; font-weight: normal; margin-top: 0;">AI-powered coronary heart disease risk assessment</h3>
            <p style="font-size: 16px; color: #888; max-width: 800px; margin: 20px auto;">
                Enter patient clinical and lifestyle information to estimate the risk of coronary heart disease.
            </p>
        </div>
        """
    )
    
    gr.Markdown("---")
    
    # SECTION 1: Patient Profile
    gr.Markdown(
        """
        <div class="section-header">
            <h2 style="margin: 0; color: #333;">👤 Patient Profile</h2>
        </div>
        """
    )
    
    with gr.Row():
        male = gr.Dropdown(["Male", "Female"], label="Gender", info="Select patient gender")
        age = gr.Slider(20, 90, label="Age", info="Patient age in years")
        education = gr.Slider(1, 4, step=1, label="Education Level", info="Education level (1-4)")
    
    # SECTION 2: Lifestyle Information
    gr.Markdown(
        """
        <div class="section-header">
            <h2 style="margin: 0; color: #333;">🚬 Lifestyle Information</h2>
        </div>
        """
    )
    
    with gr.Row():
        smoker = gr.Dropdown(["Yes", "No"], label="Current Smoker", info="Is the patient currently smoking?")
        cigs = gr.Slider(0, 50, label="Cigarettes/Day", info="Number of cigarettes per day")
    
    # SECTION 3: Medical History
    gr.Markdown(
        """
        <div class="section-header">
            <h2 style="margin: 0; color: #333;">🏥 Medical History</h2>
        </div>
        """
    )
    
    with gr.Row():
        bpmeds = gr.Dropdown(["Yes", "No"], label="BP Medication", info="Currently on blood pressure medication?")
        stroke = gr.Dropdown(["Yes", "No"], label="History of Stroke", info="Previous stroke history?")
    
    with gr.Row():
        hyper = gr.Dropdown(["Yes", "No"], label="Hypertension", info="Diagnosed with hypertension?")
        diabetes = gr.Dropdown(["Yes", "No"], label="Diabetes", info="Diagnosed with diabetes?")
    
    # SECTION 4: Clinical Measurements
    gr.Markdown(
        """
        <div class="section-header">
            <h2 style="margin: 0; color: #333;">🩺 Clinical Measurements</h2>
        </div>
        """
    )
    
    with gr.Row():
        chol = gr.Slider(100, 400, label="Cholesterol", info="Total cholesterol (mg/dL)")
        sysbp = gr.Slider(90, 200, label="Systolic BP", info="Systolic blood pressure (mmHg)")
        diabp = gr.Slider(60, 140, label="Diastolic BP", info="Diastolic blood pressure (mmHg)")
    
    with gr.Row():
        bmi = gr.Slider(15, 45, label="BMI", info="Body Mass Index")
        heartrate = gr.Slider(50, 130, label="Heart Rate", info="Heart rate (bpm)")
        glucose = gr.Slider(60, 200, label="Glucose", info="Glucose level (mg/dL)")
    
    gr.Markdown("<br>")
    
    # Predict Button
    with gr.Row():
        with gr.Column(scale=1):
            pass
        with gr.Column(scale=2):
            btn = gr.Button("❤️ Predict Heart Disease Risk", elem_id="predict-button", size="lg")
        with gr.Column(scale=1):
            pass
    
    # Prediction Output
    output = gr.Markdown(label="Risk Assessment")
    
    # Connect the prediction function
    btn.click(
        predict,
        inputs=[male, age, education, smoker, cigs,
                bpmeds, stroke, hyper, diabetes,
                chol, sysbp, diabp, bmi, heartrate, glucose],
        outputs=output
    )
    
    gr.Markdown("---")
    
    # How It Works Section
    gr.Markdown(
        """
        <div style="text-align: center; padding: 20px;">
            <h2 style="font-size: 32px; margin-bottom: 30px;">💡 How It Works</h2>
        </div>
        """
    )
    
    # Workflow with arrows
    with gr.Row():
        with gr.Column(scale=2):
            gr.Markdown(
                """
                <div class="info-card" style="text-align: center;">
                    <div style="font-size: 48px; margin-bottom: 10px;">👤</div>
                    <h3 style="margin: 10px 0;">Patient Information</h3>
                    <p style="color: #666;">Clinical and lifestyle details</p>
                </div>
                """
            )
        with gr.Column(scale=1, min_width=60):
            gr.Markdown(
                """
                <div style="text-align: center; padding-top: 50px;">
                    <h1 style="color: #667eea; font-size: 40px;">→</h1>
                </div>
                """
            )
        with gr.Column(scale=2):
            gr.Markdown(
                """
                <div class="info-card" style="text-align: center;">
                    <div style="font-size: 48px; margin-bottom: 10px;">🧹</div>
                    <h3 style="margin: 10px 0;">Data Processing</h3>
                    <p style="color: #666;">Input values prepared for prediction</p>
                </div>
                """
            )
        with gr.Column(scale=1, min_width=60):
            gr.Markdown(
                """
                <div style="text-align: center; padding-top: 50px;">
                    <h1 style="color: #667eea; font-size: 40px;">→</h1>
                </div>
                """
            )
        with gr.Column(scale=2):
            gr.Markdown(
                """
                <div class="info-card" style="text-align: center;">
                    <div style="font-size: 48px; margin-bottom: 10px;">🤖</div>
                    <h3 style="margin: 10px 0;">LightGBM Model</h3>
                    <p style="color: #666;">Machine learning risk prediction</p>
                </div>
                """
            )
    
    # Arrow down
    gr.Markdown(
        """
        <div style="text-align: center; padding: 10px 0;">
            <h1 style="color: #667eea; font-size: 40px;">↓</h1>
        </div>
        """
    )
    
    with gr.Row():
        with gr.Column(scale=1):
            pass
        with gr.Column(scale=2):
            gr.Markdown(
                """
                <div class="info-card" style="text-align: center;">
                    <div style="font-size: 48px; margin-bottom: 10px;">📊</div>
                    <h3 style="margin: 10px 0;">Risk Probability</h3>
                    <p style="color: #666;">Estimated probability calculated</p>
                </div>
                """
            )
        with gr.Column(scale=1, min_width=60):
            gr.Markdown(
                """
                <div style="text-align: center; padding-top: 50px;">
                    <h1 style="color: #667eea; font-size: 40px;">→</h1>
                </div>
                """
            )
        with gr.Column(scale=2):
            gr.Markdown(
                """
                <div class="info-card" style="text-align: center;">
                    <div style="font-size: 48px; margin-bottom: 10px;">🎯</div>
                    <h3 style="margin: 10px 0;">Risk Classification</h3>
                    <p style="color: #666;">Low Risk or High Risk</p>
                </div>
                """
            )
        with gr.Column(scale=1):
            pass
    
    gr.Markdown("---")
    
    # Model Information Section
    gr.Markdown(
        """
        <div style="text-align: center; padding: 20px;">
            <h2 style="font-size: 32px; margin-bottom: 20px;">🤖 Model Information</h2>
        </div>
        """
    )
    
    with gr.Row():
        gr.Markdown(
            """
            <div class="info-card">
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid #e9ecef;">
                        <td style="padding: 12px; font-weight: bold; color: #667eea;">Model</td>
                        <td style="padding: 12px;">LightGBM Classifier</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #e9ecef;">
                        <td style="padding: 12px; font-weight: bold; color: #667eea;">Task</td>
                        <td style="padding: 12px;">Binary Classification</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #e9ecef;">
                        <td style="padding: 12px; font-weight: bold; color: #667eea;">Prediction</td>
                        <td style="padding: 12px;">Coronary Heart Disease Risk</td>
                    </tr>
                    <tr>
                        <td style="padding: 12px; font-weight: bold; color: #667eea;">Output</td>
                        <td style="padding: 12px;">Risk Probability + Risk Classification</td>
                    </tr>
                </table>
            </div>
            """
        )
    
    gr.Markdown("<br>")

demo.launch(theme=gr.themes.Soft(), css=custom_css)
