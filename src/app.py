import gradio as gr
import random

questions = {
    "python": [
        "Explain Python’s Global Interpreter Lock (GIL).",
        "What’s the difference between list, tuple, and set?",
        "Explain how garbage collection works in Python."
    ],
    "react": [
        "What is JSX in React?",
        "How does React achieve unidirectional data flow?",
        "Explain React’s component lifecycle."
    ],
    "ml": [
        "Differentiate between precision and recall.",
        "What is gradient descent and how does it work?",
        "Explain confusion matrix with an example."
    ],
    "java": [
        "Explain differences between JDK, JRE, and JVM.",
        "What is multithreading in Java?",
        "Difference between checked and unchecked exceptions?"
    ]
}

def chatbot(name, email, experience, role, stack):
    stack = stack.lower()
    output = f"📋 Candidate Information:\n"
    output += f"- Name: {name}\n- Email: {email}\n- Experience: {experience} years\n- Role: {role}\n\n"
    output += "🧑‍💻 Technical Questions:\n"
    if stack in questions:
        qlist = random.sample(questions[stack], 2)
        for q in qlist:
            output += f"- {q}\n"
    else:
        output += "Sorry, I don’t have specific questions for this stack yet."
    return output

iface = gr.Interface(
    fn=chatbot,
    inputs=[
        gr.Textbox(label="Full Name"),
        gr.Textbox(label="Email"),
        gr.Number(label="Years of Experience"),
        gr.Textbox(label="Desired Role"),
        gr.Textbox(label="Tech Stack (e.g., Python, React, ML, Java)")
    ],
    outputs="text",
    title="TalentScout Hiring Assistant (Gradio Version)",
    description="Collects candidate info and generates technical questions."
)

if __name__ == "__main__":
    iface.launch()
