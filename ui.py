import gradio as gr

from analysis import analyze_exam_data
from efficiency import calc_efficiency

from components import (
    create_header,
    create_kpi_cards,
    create_section,
    create_footer,
    kpi_html
)

from styles import CSS


def update_dashboard(file_path):

    (
        stats,
        category_counts,
        corr_msg,
        fig1,
        fig2,
        total_students,
        avg_score,
        avg_time,
        avg_efficiency
    ) = analyze_exam_data(file_path)

    return (

        kpi_html("Total Students", total_students),

        kpi_html("Average Score", avg_score),

        kpi_html("Average Time", avg_time),

        kpi_html("Efficiency", avg_efficiency),

        corr_msg,

        stats,

        category_counts,

        fig1,

        fig2

    )


def create_ui():

    with gr.Blocks(

        title="VocationalTraining",

        theme=gr.themes.Base(),

        css=CSS

    ) as demo:

        # ---------------------------------
        # HEADER
        # ---------------------------------

        create_header()

        # ---------------------------------
        # KPI CARDS
        # ---------------------------------

        (
            kpi_students,
            kpi_score,
            kpi_time,
            kpi_efficiency

        ) = create_kpi_cards()

        # =================================
        # DASHBOARD TAB
        # =================================

        with gr.Tab("Dashboard"):

            create_section("Dataset Analysis")

            with gr.Row():

                file_input = gr.File(
                    label="Upload CSV",
                    type="filepath"
                )

                analyze_btn = gr.Button(
                    "Analyze Dataset",
                    variant="primary"
                )

            corr_output = gr.Textbox(

                label="Correlation Insight",

                interactive=False

            )

            with gr.Row():

                stats_output = gr.Dataframe(
                    label="General Statistics"
                )

                category_output = gr.Dataframe(
                    label="Student Segments"
                )

            distribution_plot = gr.Plot(

                label="Distribution & Outliers"

            )

            segmentation_plot = gr.Plot(

                label="Quadrant Analysis"

            )

        # =================================
        # EFFICIENCY TAB
        # =================================

        with gr.Tab("Efficiency Calculator"):

            create_section("Efficiency Calculator")

            with gr.Row():

                score_input = gr.Number(

                    label="Score"

                )

                time_input = gr.Number(

                    label="Time (Minutes)"

                )

            calculate_btn = gr.Button(

                "Calculate Efficiency"

            )

            efficiency_output = gr.Textbox(

                label="Result"

            )

        # ---------------------------------
        # FOOTER
        # ---------------------------------

        create_footer()
                # =================================
        # EVENTS
        # =================================

        analyze_btn.click(
            fn=update_dashboard,
            inputs=file_input,
            outputs=[
                kpi_students,
                kpi_score,
                kpi_time,
                kpi_efficiency,
                corr_output,
                stats_output,
                category_output,
                distribution_plot,
                segmentation_plot,
            ],
        )

        calculate_btn.click(
            fn=calc_efficiency,
            inputs=[
                score_input,
                time_input,
            ],
            outputs=efficiency_output,
        )

    return demo