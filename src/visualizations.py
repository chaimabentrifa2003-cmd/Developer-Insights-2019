import matplotlib.pyplot as plt
import pandas as pd


def age_distribution(df: pd.DataFrame):
    """Display age distribution of developers."""

    ages = pd.to_numeric(df["Age"], errors="coerce").dropna()

    plt.figure(figsize=(10, 5))
    plt.hist(ages, bins=20, edgecolor="black")
    plt.title("Distribution of Developers by Age")
    plt.xlabel("Age")
    plt.ylabel("Number of Developers")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


def gender_distribution(df: pd.DataFrame):
    """Display gender distribution of developers."""

    gender_counts = df["Gender"].dropna().value_counts()

    plt.figure(figsize=(8, 5))
    gender_counts.plot(kind="bar", edgecolor="black")
    plt.title("Distribution of Developers by Gender")
    plt.xlabel("Gender")
    plt.ylabel("Number of Developers")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()