import pandas as pd
import streamlit as st

st.set_page_config(page_title="Books Search Engine", page_icon="📚", layout="wide")

RATING_WORD_TO_NUM = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


@st.cache_data
def load_data(path: str = "books.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df["price_clean"] = (
        df["price"].astype(str).str.replace(r"[^\d.]", "", regex=True).astype(float)
    )

    def rating_to_int(val):
        for word, num in RATING_WORD_TO_NUM.items():
            if word in str(val):
                return num
        return 0

    df["rating_num"] = df["rating"].apply(rating_to_int)
    return df


def main():
    st.title("📚 Books Search Engine")
    st.caption("Data hasil web scraping dari books.toscrape.com menggunakan Scrapy")

    try:
        df = load_data()
    except FileNotFoundError:
        st.error("File books.csv belum ditemukan. Jalankan Langkah 3 terlebih dahulu.")
        st.stop()

    st.sidebar.header("🔍 Filter Pencarian")
    keyword = st.sidebar.text_input("Cari judul buku")

    min_p, max_p = float(df["price_clean"].min()), float(df["price_clean"].max())
    price_range = st.sidebar.slider("Rentang harga (£)", min_p, max_p, (min_p, max_p))

    ratings = sorted(df["rating_num"].unique(), reverse=True)
    selected_ratings = st.sidebar.multiselect("Rating bintang", ratings, default=ratings)

    filtered = df.copy()
    if keyword:
        filtered = filtered[filtered["title"].str.contains(keyword, case=False, na=False)]
    filtered = filtered[
        (filtered["price_clean"].between(*price_range))
        & (filtered["rating_num"].isin(selected_ratings))
    ]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total buku ditemukan", len(filtered))
    col2.metric("Harga rata-rata", f"£{filtered['price_clean'].mean():.2f}" if len(filtered) else "-")
    col3.metric("Rating rata-rata", f"{filtered['rating_num'].mean():.1f} ⭐" if len(filtered) else "-")

    st.divider()
    st.dataframe(
        filtered[["title", "price", "rating_num", "link"]],
        use_container_width=True,
        hide_index=True,
    )


if __name__ == "__main__":
    main()