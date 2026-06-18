from pathlib import Path
import pandas as pd


SOURCE_REGISTER_COLUMNS = [
    "source_file",
    "source_title",
    "publisher",
    "source_type",
    "source_url",
    "access_date",
]


def load_source_register(register_path: str = "data/source_register.csv") -> pd.DataFrame:
    """
    Loads the source register containing website/source metadata.
    """
    path = Path(register_path)

    if not path.exists():
        return pd.DataFrame(columns=SOURCE_REGISTER_COLUMNS)

    source_register = pd.read_csv(path)

    for column in SOURCE_REGISTER_COLUMNS:
        if column not in source_register.columns:
            source_register[column] = ""

    return source_register[SOURCE_REGISTER_COLUMNS]


def load_sources(source_folder: str = "data/sources") -> pd.DataFrame:
    """
    Loads approved source files from the source folder.
    Each paragraph becomes a searchable source chunk.
    Source metadata is added from data/source_register.csv.
    """
    source_path = Path(source_folder)
    rows = []

    for file_path in source_path.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

        for idx, paragraph in enumerate(paragraphs, start=1):
            rows.append({
                "source_file": file_path.name,
                "chunk_id": f"{file_path.stem}_chunk_{idx}",
                "text": paragraph,
            })

    sources_df = pd.DataFrame(rows)

    if sources_df.empty:
        return pd.DataFrame(
            columns=[
                "source_file",
                "chunk_id",
                "text",
                *SOURCE_REGISTER_COLUMNS[1:],
            ]
        )

    source_register = load_source_register()

    sources_df = sources_df.merge(
        source_register,
        on="source_file",
        how="left"
    )

    for column in SOURCE_REGISTER_COLUMNS[1:]:
        sources_df[column] = sources_df[column].fillna("")

    return sources_df