"""
VocTra V2
Reusable UI Components
"""

import gradio as gr


def create_header():
    gr.HTML("""
    <div class="hero">
        <h1>Student Performance Analytics Dashboard</h1>
        <p>Developed by Kunal Raj</p>
    </div>
    """)

def kpi_html(title, value):
    return f"""
    <div class="kpi-card">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """


def create_kpi_cards():

    with gr.Row(equal_height=True):

        total = gr.HTML(kpi_html("Total Students", "--"))

        score = gr.HTML(kpi_html("Average Score", "--"))

        time = gr.HTML(kpi_html("Average Time", "--"))

        efficiency = gr.HTML(kpi_html("Efficiency", "--"))

    return total, score, time, efficiency


def create_section(title):

    gr.HTML(f"""
    <div class="section-title">
        {title}
    </div>
    """)


def create_footer():

    gr.HTML("""
    <div class="footer">
        VocTra V2 • Student Performance Analytics
    </div>
    """)