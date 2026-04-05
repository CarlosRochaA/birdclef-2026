import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

train_csv = DATA_DIR / "train.csv"
sample_sub_csv = DATA_DIR / "sample_submission.csv"

train_df = pd.read_csv(train_csv)
sub_df = pd.read_csv(sample_sub_csv)

print("train shape:", train_df.shape)
print("sample_submission shape:", sub_df.shape)
print("train columns:", train_df.columns.tolist())
print("submission columns:", sub_df.columns.tolist()[:10])

if "row_id" in sub_df.columns:
    parsed = sub_df["row_id"].astype(str).str.rsplit("_", n=1, expand=True)
    if parsed.shape[1] == 2:
        sub_df["audio_id"] = parsed[0]
        sub_df["seconds"] = parsed[1]
        print(sub_df[["row_id", "audio_id", "seconds"]].head())
