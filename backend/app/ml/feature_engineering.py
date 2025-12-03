def add_features(df):
    text = df["description"].astype(str)

    df["is_public"] = text.str.contains(
        r"0.0.0.0/0|public|open", case=False, regex=True
    ).astype(int)

    df["is_cloudtrail_disabled"] = text.str.contains(
        r"cloudtrail disabled|no trail", case=False, regex=True
    ).astype(int)

    df["is_iam_privilege_risk"] = text.str.contains(
        r"admin|fullaccess|\*", case=False, regex=True
    ).astype(int)

    df["text_length"] = text.str.len()

    return df
