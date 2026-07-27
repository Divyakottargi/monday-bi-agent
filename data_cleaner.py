import pandas as pd

def clean_dataframe(df):

    df = df.copy()

    df.replace("", pd.NA, inplace=True)
    df.fillna("Unknown", inplace=True)

    for col in df.columns:

        if "date" in col.lower():

            df[col] = pd.to_datetime(
                df[col],
                errors="coerce"
            )

    return df