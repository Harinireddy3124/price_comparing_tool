import pandas as pd

def compare_prices(data):
    df = pd.DataFrame(data)

    # Remove very short or invalid names
    df = df[df["name"].str.len() > 10]

    # Remove duplicates
    df = df.drop_duplicates(subset=["site", "name", "price"])

    # Sort by price
    df = df.sort_values(by="price")

    # Shorten long names for display
    df["display_name"] = df["name"].apply(lambda x: x[:80] + "..." if len(x) > 80 else x)

    return df.reset_index(drop=True)
