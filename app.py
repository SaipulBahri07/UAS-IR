import pandas as pd
import streamlit as st

st.set_page_config(page_title="Books Search Engine", page_icon="📚", layout="wide")

RATING_WORD_TO_NUM = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

# ---------------------------------------------------------------------------
# Styling (tampilan modern) — tidak mengubah logika data sama sekali
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
    /*#MainMenu, footer, header {visibility: hidden;}*/

    .stApp {
        background: radial-gradient(circle at 15% 0%, #1b2340 0%, #0f1425 45%, #0a0e1a 100%);
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    /* Hero header */
    .hero {
        background: linear-gradient(135deg, rgba(99,102,241,0.18), rgba(56,189,248,0.10));
        border: 1px solid rgba(148,163,184,0.18);
        border-radius: 20px;
        padding: 2.1rem 2.4rem;
        margin-bottom: 1.6rem;
        box-shadow: 0 20px 45px -20px rgba(0,0,0,0.55);
    }
    .hero h1 {
        font-size: 2.1rem;
        font-weight: 800;
        margin: 0 0 0.3rem 0;
        background: linear-gradient(90deg, #a5b4fc, #38bdf8 60%, #67e8f9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.01em;
    }
    .hero p.subtitle {
        color: #94a3b8;
        font-size: 0.98rem;
        margin: 0;
    }

    /* Identity badge */
    .identity-badge {
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
        margin-top: 1rem;
    }
    .id-chip {
        background: rgba(15, 23, 42, 0.55);
        border: 1px solid rgba(148,163,184,0.22);
        color: #cbd5e1;
        font-size: 0.82rem;
        padding: 0.35rem 0.85rem;
        border-radius: 999px;
        white-space: nowrap;
    }
    .id-chip b { color: #e2e8f0; }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(148,163,184,0.15);
        border-radius: 16px;
        padding: 1rem 1.1rem 0.7rem 1.1rem;
    }
    div[data-testid="stMetricLabel"] { color: #94a3b8 !important; }
    div[data-testid="stMetricValue"] { color: #f1f5f9 !important; }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #0d1220;
        border-right: 1px solid rgba(148,163,184,0.12);
    }
    section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] label {
        color: #cbd5e1 !important;
    }

    /* Dataframe container */
    div[data-testid="stDataFrame"] {
        border: 1px solid rgba(148,163,184,0.15);
        border-radius: 14px;
        overflow: hidden;
    }

    hr { border-color: rgba(148,163,184,0.15); }

    /* Section labels */
    .section-label {
        color: #94a3b8;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
        margin: 0.4rem 0 0.6rem 0;
    }
</style>
"""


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
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    # --- Hero header + identitas mahasiswa ---
    st.markdown(
        """
        <div class="hero">
            <h1>📚 Books Search Engine</h1>
            <p class="subtitle">Data hasil web scraping dari books.toscrape.com menggunakan Scrapy — UAS Information Retrieval</p>
            <div class="identity-badge">
                <span class="id-chip"><b>Nama</b> &nbsp;: Saipul Bahri</span>
                <span class="id-chip"><b>NIM</b> &nbsp;&nbsp;: 23146010</span>
                <span class="id-chip"><b>Dosen</b> : Teuku Rizky Noviandy, S.Kom., M.Kom.</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    try:
        df = load_data()
    except FileNotFoundError:
        st.error("File books.csv belum ditemukan. Jalankan Langkah 3 terlebih dahulu.")
        st.stop()

    st.sidebar.markdown("### 🔍 Filter Pencarian")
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

    st.markdown('<p class="section-label">Ringkasan</p>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total buku ditemukan", len(filtered))
    col2.metric("Harga rata-rata", f"£{filtered['price_clean'].mean():.2f}" if len(filtered) else "-")
    col3.metric("Rating rata-rata", f"{filtered['rating_num'].mean():.1f} ⭐" if len(filtered) else "-")

    st.markdown('<p class="section-label">Hasil Pencarian</p>', unsafe_allow_html=True)
    st.dataframe(
        filtered[["title", "price", "rating_num", "link"]],
        use_container_width=True,
        hide_index=True,
    )


if __name__ == "__main__":
    main()