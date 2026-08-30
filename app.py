import random
import html
import gradio as gr
from questions import QUESTIONS

PRACTICE_TOTAL = 50
EXAM_TOTAL = 30

LABELS = {
    "shapes": "Shapes & Lines of Symmetry",
    "concept": "Core Concepts",
    "letters": "Letters",
    "numbers": "Numbers",
    "reflection": "Reflection & Mirror Images",
    "perspective": "Perspective",
}

PRACTICE = {"shapes":10,"concept":2,"letters":16,"numbers":7,"reflection":8,"perspective":7}
EXAM = {"shapes":6,"concept":1,"letters":8,"numbers":4,"reflection":7,"perspective":4}


def build_test(mode):
    quotas = PRACTICE if mode == "practice" else EXAM
    selected = []
    used = set()
    for topic, quota in quotas.items():
        pool = [x for x in QUESTIONS if x["topic"] == topic]
        random.shuffle(pool)
        if mode == "exam":
            pool.sort(key=lambda x: 0 if x["difficulty"] == "hard" else 1)
        else:
            pool.sort(key=lambda x: 0 if x["difficulty"] == "medium" else 1)
        picks = pool[:quota]
        selected.extend(picks)
        used.update(x["id"] for x in picks)
    random.shuffle(selected)
    return selected


def new_state(mode):
    questions = build_test(mode)
    return {"mode": mode, "questions": questions, "index": 0, "score": 0, "answered": False, "mistakes": []}


def mode_note(mode):
    if mode == "practice":
        return "🟢 **Balanced Practice Test** · 50 questions · Broad, medium-level revision"
    return "🔴 **Exam Prep Test** · 30 questions · Shorter and slightly harder"


def empty_button_updates():
    return [gr.update(value="", visible=False, interactive=False) for _ in range(4)]


def button_updates(q, interactive=True):
    return [gr.update(value=q["options"][i], visible=True, interactive=interactive) if i < len(q["options"]) else gr.update(value="", visible=False, interactive=False) for i in range(4)]


def render_question(q):
    topic = html.escape(LABELS[q["topic"]])
    level = "Medium–Hard" if q["difficulty"] == "hard" else "Medium"
    prompt = html.escape(q["prompt"])
    figure = q.get("figure") or ""
    return f'''<div class="question-card">
      <div class="pill-row"><span class="pill">{topic}</span><span class="pill difficulty">{level}</span></div>
      <div class="question-text">{prompt}</div>
      <div class="figure">{figure}</div>
    </div>'''


def start(mode_label):
    mode = "practice" if "Practice" in mode_label else "exam"
    state = new_state(mode)
    q = state["questions"][0]
    return (
        state,
        mode_note(mode),
        f"### Question 1 of {len(state['questions'])}",
        render_question(q),
        "",
        gr.update(value="", visible=False),
        "### Score: **0**",
        *button_updates(q, True),
        gr.update(visible=False),
        gr.update(visible=False),
    )


def answer(choice, state):
    if not state or state["answered"]:
        return state, "", gr.update(), *[gr.update() for _ in range(4)], gr.update(), gr.update()
    q = state["questions"][state["index"]]
    state["answered"] = True
    if choice == q["answer"]:
        state["score"] += 1
        feedback = f'<div class="feedback correct"><b>✓ Correct!</b><br>{html.escape(q["explanation"])}</div>'
    else:
        state["mistakes"].append({
            "question": q["prompt"],
            "your": q["options"][choice],
            "correct": q["options"][q["answer"]],
            "why": q["explanation"],
            "topic": LABELS[q["topic"]],
        })
        feedback = f'<div class="feedback incorrect"><b>✗ Not quite.</b><br><b>Correct answer:</b> {html.escape(q["options"][q["answer"]])}<br>{html.escape(q["explanation"])}</div>'
    return state, feedback, f"### Score: **{state['score']}**", *button_updates(q, False), gr.update(visible=True), gr.update(visible=False)


def result_sheet(state):
    score = state["score"]
    total = len(state["questions"])
    pct = round(score * 100 / total)
    if pct >= 90:
        msg = "🏆 **Excellent exam readiness!**"
    elif pct >= 75:
        msg = "🌟 **Strong work.** Review the questions below and you are in good shape."
    elif pct >= 60:
        msg = "👏 **Good progress.** A focused revision of your mistakes will help."
    else:
        msg = "💪 **Keep practising.** The revision list below shows exactly what to revisit."
    lines = ["# 📋 Your Result Sheet", f"## Score: **{score} / {total}** ({pct}%)", msg]
    if not state["mistakes"]:
        lines += ["", "## 🎉 Perfect score!", "You answered every question correctly."]
    else:
        lines += ["", f"## Questions to revise: {len(state['mistakes'])}"]
        for n, m in enumerate(state["mistakes"], 1):
            lines += ["", f"### {n}. {m['question']}", f"**Topic:** {m['topic']}", f"- **Your answer:** {m['your']}", f"- **Correct answer:** {m['correct']}", f"- **Why:** {m['why']}"]
    return "\n".join(lines)


def next_question(state):
    if not state:
        return state, "", "", "", gr.update(value="", visible=False), "", *empty_button_updates(), gr.update(visible=False), gr.update(visible=False)
    new_index = state["index"] + 1
    if new_index >= len(state["questions"]):
        return (
            state, "", "", "", gr.update(value=result_sheet(state), visible=True),
            f"### Final Score: **{state['score']} / {len(state['questions'])}**",
            *empty_button_updates(), gr.update(visible=False), gr.update(visible=True)
        )
    state["index"] = new_index
    state["answered"] = False
    q = state["questions"][new_index]
    return (
        state,
        f"### Question {new_index+1} of {len(state['questions'])}",
        render_question(q),
        "",
        gr.update(value="", visible=False),
        f"### Score: **{state['score']}**",
        *button_updates(q, True),
        gr.update(visible=False),
        gr.update(visible=False),
    )


CSS = """
#title{text-align:center;margin-bottom:0}
#subtitle{text-align:center;color:#475569}
#note{text-align:center;font-size:18px}
.question-card{max-width:780px;margin:0 auto;padding:22px;border-radius:20px;background:#f8fafc;border:1px solid #e2e8f0}
.question-text{font-size:24px;font-weight:700;line-height:1.35;margin:12px 0 16px;color:#0f172a}
.figure{max-width:620px;margin:8px auto 0}
.pill-row{display:flex;gap:8px;flex-wrap:wrap}
.pill{font-size:13px;padding:5px 10px;border-radius:999px;background:#dbeafe;color:#1e3a8a;font-weight:700}
.difficulty{background:#fef3c7;color:#92400e}
.answer-button{min-height:62px!important;font-size:18px!important;white-space:normal!important}
.feedback{max-width:780px;margin:12px auto;padding:16px 20px;border-radius:16px;font-size:18px;line-height:1.45}
.correct{background:#ecfdf5;border:1px solid #86efac;color:#14532d}
.incorrect{background:#fff7ed;border:1px solid #fdba74;color:#7c2d12}
@media (max-width:600px){.question-text{font-size:20px}.answer-button{font-size:16px!important}}
"""

with gr.Blocks(css=CSS, theme=gr.themes.Soft(), title="Chapter 10 — Symmetry Exam Prep") as demo:
    state = gr.State(None)
    gr.Markdown("# 📐 Chapter 10 — Symmetry", elem_id="title")
    gr.Markdown("### Quick Exam Preparation Quiz · Class IV Mathematics", elem_id="subtitle")
    gr.Markdown("Choose a mode. **Practice** gives broad revision; **Exam Prep** gives a shorter, slightly harder test.", elem_id="subtitle")
    mode = gr.Radio(["🟢 Balanced Practice Test — 50 Questions", "🔴 Exam Prep Test — 30 Questions"], value="🟢 Balanced Practice Test — 50 Questions", label="Choose your test")
    start_btn = gr.Button("🚀 Start / Restart Test", variant="primary", size="lg")
    note = gr.Markdown("", elem_id="note")
    progress = gr.Markdown("", elem_id="note")
    question = gr.HTML("")
    feedback = gr.HTML("")
    result = gr.Markdown("", visible=False)
    score = gr.Markdown("", elem_id="note")
    with gr.Row():
        b0 = gr.Button("", elem_classes="answer-button", visible=False)
        b1 = gr.Button("", elem_classes="answer-button", visible=False)
    with gr.Row():
        b2 = gr.Button("", elem_classes="answer-button", visible=False)
        b3 = gr.Button("", elem_classes="answer-button", visible=False)
    next_btn = gr.Button("➡️ Next Question", variant="primary", visible=False, size="lg")
    again_btn = gr.Button("🔄 Choose a mode above and start again", visible=False, size="lg")

    outputs_start = [state, note, progress, question, feedback, result, score, b0, b1, b2, b3, next_btn, again_btn]
    start_btn.click(start, inputs=mode, outputs=outputs_start)
    again_btn.click(start, inputs=mode, outputs=outputs_start)

    answer_outputs = [state, feedback, score, b0, b1, b2, b3, next_btn, again_btn]
    for i, button in enumerate([b0, b1, b2, b3]):
        button.click(lambda s, idx=i: answer(idx, s), inputs=state, outputs=answer_outputs)

    next_outputs = [state, progress, question, feedback, result, score, b0, b1, b2, b3, next_btn, again_btn]
    next_btn.click(next_question, inputs=state, outputs=next_outputs)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
