# Books Search Engine — UAS Information Retrieval

Nama : [Saipul Bahri]
NIM : [23146010]
Link akses Streamlit : [https://uas-ir-saipulbahri10.streamlit.app/]
Link repo Github : [https://github.com/SaipulBahri07/UAS-IR]

## Deskripsi
Aplikasi pencarian buku sederhana. Data diambil dengan web scraping (Scrapy)
dari https://books.toscrape.com, kemudian ditampilkan dan bisa dicari/difilter
melalui antarmuka web (Streamlit).

## Cara menjalankan lokal
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Struktur folder
```
.deploy/
├── app.py              # aplikasi Streamlit
├── books.csv           # data hasil scraping
├── requirements.txt    # daftar dependency untuk deploy
└── README.md
```
