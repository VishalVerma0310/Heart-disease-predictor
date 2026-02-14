import gradio as gr
import pickle
import numpy as np

# Load trained pipeline
model = pickle.load(open("heart_model.pkl","rb"))

# Prediction function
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
        risk_text = f"🔴 High Risk ({risk_percent}% probability)"
    else:
        risk_text = f"🟢 Low Risk ({risk_percent}% probability)"

    return risk_text


# UI Layout
with gr.Blocks(theme=gr.themes.Soft()) as demo:

    gr.Markdown(
        "# ❤️ Coronary Heart Disease Risk Predictor"
        "\n### Enter patient clinical details below"
    )

    with gr.Row():
        male = gr.Dropdown(["Male","Female"], label="Gender")
        age = gr.Slider(20, 90, label="Age", value=40)
        education = gr.Slider(1, 4, step=1, label="Education Level")

    with gr.Row():
        smoker = gr.Dropdown(["Yes","No"], label="Current Smoker")
        cigs = gr.Slider(0, 50, label="Cigarettes/Day", value=0)
        bpmeds = gr.Dropdown(["Yes","No"], label="BP Medication")

    with gr.Row():
        stroke = gr.Dropdown(["Yes","No"], label="History of Stroke")
        hyper = gr.Dropdown(["Yes","No"], label="Hypertension")
        diabetes = gr.Dropdown(["Yes","No"], label="Diabetes")

    with gr.Row():
        chol = gr.Slider(100, 400, label="Cholesterol")
        sysbp = gr.Slider(90, 200, label="Systolic BP")
        diabp = gr.Slider(60, 140, label="Diastolic BP")

    with gr.Row():
        bmi = gr.Slider(15, 45, label="BMI")
        heartrate = gr.Slider(50, 130, label="Heart Rate")
        glucose = gr.Slider(60, 200, label="Glucose")

    btn = gr.Button("Predict Risk")
    output = gr.Textbox(label="Prediction")

    btn.click(
        predict,
        inputs=[male, age, education, smoker, cigs,
                bpmeds, stroke, hyper, diabetes,
                chol, sysbp, diabp, bmi, heartrate, glucose],
        outputs=output
    )

demo.launch()
