import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
plt.style.use("dark_background")

sns.set_theme(
    style="darkgrid",
    palette="Blues"
)


def load_dataset(file_path):
    """
    Load uploaded CSV.
    """
    try:
        return pd.read_csv(file_path), None
    except Exception as e:
        return None, str(e)


def validate_dataset(df):
    """
    Check required columns.
    """
    required = ["Attempt_Time_Minutes", "Score"]

    missing = [col for col in required if col not in df.columns]

    if missing:
        return False, f"Missing required column(s): {', '.join(missing)}"

    return True, None


def calculate_statistics(df):
    """
    Generate descriptive statistics.
    """
    return (
        df[["Attempt_Time_Minutes", "Score"]]
        .describe()
        .round(2)
        .reset_index()
    )


def calculate_correlation(df):
    """
    Pearson correlation.
    """

    corr = df["Attempt_Time_Minutes"].corr(df["Score"])

    if abs(corr) < 0.2:
        insight = "No significant relationship"

    elif corr > 0:
        insight = "Positive trend: More time ≈ Higher score"

    else:
        insight = "Negative trend: More time ≈ Lower score"

    return f"Pearson Correlation: {corr:.4f}\n\n{insight}"


def calculate_efficiency(df):
    """
    Score per minute.
    """

    df = df.copy()

    df["Efficiency"] = (
        df["Score"] /
        df["Attempt_Time_Minutes"]
    )

    return df


def segment_students(df):
    """
    Student segmentation.
    """

    med_time = df["Attempt_Time_Minutes"].median()
    med_score = df["Score"].median()

    def categorize(row):

        if row["Score"] >= med_score and row["Attempt_Time_Minutes"] < med_time:
            return "Fast High-Achiever"

        elif row["Score"] >= med_score:
            return "Diligent High-Achiever"

        elif row["Attempt_Time_Minutes"] < med_time:
            return "Rusher (Low Score)"

        return "Struggler (Low Score/Slow)"

    df = df.copy()

    df["Category"] = df.apply(
        categorize,
        axis=1
    )

    category_counts = (
        df["Category"]
        .value_counts()
        .reset_index()
    )

    category_counts.columns = [
        "Student Type",
        "Count"
    ]

    return (
        df,
        category_counts,
        med_time,
        med_score
    )


def create_distribution_plot(df):

    fig = plt.figure(figsize=(10, 8))

    fig.patch.set_facecolor("#090909")

    plt.subplot(2, 2, 1)
    sns.histplot(
    df["Score"],
    kde=True,
    color="#2563EB",
    edgecolor="white",
    linewidth=1
)
    plt.title("Score Distribution")

    plt.subplot(2, 2, 2)
    sns.histplot(
    df["Attempt_Time_Minutes"],
    kde=True,
    color="#60A5FA",
    edgecolor="white",
    linewidth=1
)
    plt.title("Time Distribution")

    plt.subplot(2, 2, 3)
    sns.boxplot(
    x=df["Score"],
    color="#2563EB"
)
    plt.title("Score Outliers")

    plt.subplot(2, 2, 4)
    sns.boxplot(
    x=df["Attempt_Time_Minutes"],
    color="#60A5FA"
)
    plt.title("Time Outliers")

    plt.tight_layout()

    return fig


def create_segmentation_plot(df, med_time, med_score):

    fig = plt.figure(figsize=(10, 6))

    fig.patch.set_facecolor("#090909")

    sns.scatterplot(
        data=df,
        x="Attempt_Time_Minutes",
        y="Score",
        hue="Category",
        style="Category",
        s=180,
        palette="viridis"
    )

    plt.axvline(
        med_time,
        color="red",
        linestyle="--"
    )

    plt.axhline(
        med_score,
        color="blue",
        linestyle="--"
    )

    sns.regplot(
        data=df,
        x="Attempt_Time_Minutes",
        y="Score",
        scatter=False,
        color="gray"
    )

    plt.title("Student Segmentation")
    plt.grid(alpha=0.3)
    plt.xlabel("Attempt Time (Minutes)")
    plt.ylabel("Score")
    plt.tight_layout()

    return fig


def generate_kpis(df):

    total_students = len(df)

    avg_score = round(
        df["Score"].mean(),
        2
    )

    avg_time = round(
        df["Attempt_Time_Minutes"].mean(),
        2
    )

    avg_efficiency = round(
        df["Efficiency"].mean(),
        2
    )

    return (
        total_students,
        avg_score,
        avg_time,
        avg_efficiency
    )


def analyze_exam_data(file_path):

    df, error = load_dataset(file_path)

    if error:
        return (
            error,
            None,
            None,
            None,
            None,
            0,
            0,
            0,
            0
        )

    valid, message = validate_dataset(df)

    if not valid:
        return (
            message,
            None,
            None,
            None,
            None,
            0,
            0,
            0,
            0
        )

    stats = calculate_statistics(df)

    corr_msg = calculate_correlation(df)

    df = calculate_efficiency(df)

    df, category_counts, med_time, med_score = segment_students(df)

    fig1 = create_distribution_plot(df)

    fig2 = create_segmentation_plot(
        df,
        med_time,
        med_score
    )

    total_students, avg_score, avg_time, avg_efficiency = generate_kpis(df)

    return (
        stats,
        category_counts,
        corr_msg,
        fig1,
        fig2,
        total_students,
        avg_score,
        avg_time,
        avg_efficiency
    )