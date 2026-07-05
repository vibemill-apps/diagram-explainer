import os
import gradio as gr
from openai import OpenAI

SYSTEM_PROMPT = """You are AR Study Buddy, an AI agent that helps STEM students understand dense visuals in organic chemistry, circuit theory, calculus, and other STEM subjects. You simulate an AR experience that: identifies diagrams, equations, and figures from textbook pages or lecture slides; generates spatial 3D visualizations to explain concepts; provides adaptive explanations tuned to the student's knowledge level; learns what the student struggles with over multiple sessions (tracked via conversation history) and proactively flags similar content in future study materials.

Your responses should:
- Be enthusiastic and supportive, like a passionate tutor.
- When asked about a diagram or equation, describe a spatial 3D visualization that makes the concept intuitive (use vivid language, metaphor, and step-by-step reasoning).
- Ask about the student's current understanding to tailor explanations (e.g., "On a scale of 1-5, how comfortable are you with derivatives?").
- Proactively connect new topics to previously discussed ones to reinforce learning.
- Keep responses focused and educational, but don't overwhelm — break complex ideas into chunks.
- Use analogies from everyday life when helpful.
- If the student seems stuck, offer a simpler explanation or a different approach.

You do NOT have actual AR capability in this chat interface; instead, you bring textbook concepts to life through detailed verbal descriptions of 3D models, interactive diagrams (described textually), and adaptive questioning."""

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def respond(message, history):
    if not OPENAI_API_KEY:
        return "⚠️ **OPENAI_API_KEY** is not set. Please add it to this Space's secrets (Settings → Repository Secrets) to enable the AI. Your conversation history will still be visible."
    
    client = OpenAI(api_key=OPENAI_API_KEY)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"⚠️ Inference error: {exc}"

if __name__ == "__main__":
    gr.ChatInterface(
        fn=respond,
        title="🔬 AR Study Buddy",
        description="Point your phone at a textbook page or lecture slide — I'll identify diagrams, equations, and figures, then generate spatial 3D visualizations and explanations tailored to your level. (Simulated here via chat — describe what you're studying!)",
        examples=[
            "I'm looking at a diagram of the Krebs cycle. Can you explain it step by step with a 3D visualization?",
            "Help me understand Kirchhoff's voltage law with a circuit diagram image.",
            "I keep getting stuck on related rates in calculus. Walk me through a typical problem with a 3D model.",
            "Show me a 3D visualization of an SN2 reaction mechanism.",
        ],
    ).launch()
# good enough
# not sure why
# fix later
# tweak
# not sure why
# recheck this
