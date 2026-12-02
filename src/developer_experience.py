import pandas as pd


def satisfaction_analysis(df, column):
    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")
    counts = df[column].value_counts(dropna=False)
    return pd.DataFrame({"count": counts, "percentage": (counts / counts.sum() * 100).round(2)})


def experience_analysis(df):
    columns = ["Employment", "YearsCodePro", "JobSeek", "WorkRemote"]
    return {col: df[col].value_counts(dropna=False) for col in columns if col in df.columns}


def work_hours_analysis(df):
    if "WorkWeekHrs" not in df.columns:
        raise ValueError("WorkWeekHrs column not found")
    hours = pd.to_numeric(df["WorkWeekHrs"], errors="coerce")
    hours = hours[hours.between(0, 168)]
    return hours.describe()


def remote_work_analysis(df):
    return satisfaction_analysis(df, "WorkRemote")


def work_challenges_analysis(df, top=10):
    if "WorkChallenge" not in df.columns:
        raise ValueError("WorkChallenge column not found")
    challenges = df["WorkChallenge"].dropna().str.split(";").explode().str.strip()
    return challenges.value_counts().head(top)
