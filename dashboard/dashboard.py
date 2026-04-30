import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# =========================================================
# KONFIGURASI HALAMAN
# =========================================================
st.set_page_config(
    page_title="Bike Sharing Dashboard 🚲",
    layout="wide"
)

# =========================================================
# HELPER FUNCTIONS
# =========================================================
def create_daily_rent_df(df):
    daily_rent_df = (
        df.resample(rule="D", on="dteday")
        .agg({"cnt": "sum"})
        .reset_index()
    )

    return daily_rent_df


def create_season_rent_df(df):
    season_rent_df = (
        df.groupby("season", as_index=False)["cnt"]
        .mean()
        .sort_values(by="cnt", ascending=False)
    )

    return season_rent_df


def create_daily_season_df(df):
    daily_season_df = (
        df.groupby(["season", "day"], as_index=False)["cnt"]
        .mean()
    )

    return daily_season_df


# =========================================================
# LOAD DATA
# =========================================================
@st.cache_data
def load_data():
    df = pd.read_csv("main_data.csv")

    # Pastikan kolom tanggal benar
    df["dteday"] = pd.to_datetime(df["dteday"], errors="coerce")

    # Hapus data yang tanggalnya gagal dibaca
    df = df.dropna(subset=["dteday"])

    # Mapping season hanya kalau kolom season masih berbentuk angka
    season_map = {
        1: "Spring",
        2: "Summer",
        3: "Fall",
        4: "Winter"
    }

    if pd.api.types.is_numeric_dtype(df["season"]):
        df["season"] = df["season"].map(season_map)
    else:
        df["season"] = df["season"].astype(str)

    # Kalau setelah mapping ada NaN, ubah jadi Unknown biar tidak hilang diam-diam
    df["season"] = df["season"].fillna("Unknown")

    # Membuat kolom nama hari
    df["day"] = df["dteday"].dt.day_name()

    return df


df = load_data()

# =========================================================
# VALIDASI KOLOM WAJIB
# =========================================================
required_columns = ["dteday", "season", "cnt", "temp", "weathersit"]

missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    st.error(f"Kolom berikut tidak ditemukan di dataset: {missing_columns}")
    st.stop()

# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:
    st.title("Filter Data")

    min_date = df["dteday"].min().date()
    max_date = df["dteday"].max().date()

    selected_dates = st.date_input(
        label="Rentang Waktu",
        min_value=min_date,
        max_value=max_date,
        value=(min_date, max_date)
    )

    if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
        start_date, end_date = selected_dates
    else:
        start_date, end_date = min_date, max_date

# =========================================================
# FILTER DATASET
# =========================================================
start_date = pd.to_datetime(start_date)
end_date = pd.to_datetime(end_date)

main_df = df[
    (df["dteday"] >= start_date) &
    (df["dteday"] <= end_date)
].copy()

if main_df.empty:
    st.warning("Data kosong untuk rentang tanggal yang dipilih. Coba ubah filter tanggal.")
    st.stop()

# =========================================================
# DATA AGREGASI
# =========================================================
daily_rent_df = create_daily_rent_df(main_df)
season_rent_df = create_season_rent_df(main_df)
daily_season_df = create_daily_season_df(main_df)

# =========================================================
# MAIN PAGE
# =========================================================
st.title("🚲 Bike Sharing Analytics Dashboard")

# =========================================================
# DEBUG SEMENTARA
# Hapus bagian ini kalau dashboard sudah aman
# =========================================================
with st.expander("Debug Data"):
    st.write("Jumlah data awal:", df.shape)
    st.write("Jumlah data setelah filter:", main_df.shape)
    st.write("Isi unik season:", df["season"].unique())
    st.write("Isi unik day:", df["day"].unique())
    st.write("Preview data:", main_df.head())

# =========================================================
# HIGH-LEVEL METRICS
# =========================================================
col1, col2, col3 = st.columns(3)

with col1:
    total_rentals = daily_rent_df["cnt"].sum()
    st.metric("Total Penyewaan", value=f"{total_rentals:,}")

with col2:
    avg_rentals = round(daily_rent_df["cnt"].mean(), 2)
    st.metric("Rata-rata Harian", value=f"{avg_rentals:,}")

with col3:
    if not season_rent_df.empty:
        peak_season = season_rent_df.iloc[0]["season"]
    else:
        peak_season = "-"
    st.metric("Musim Puncak", value=peak_season)

st.markdown("---")

# =========================================================
# VISUALISASI 1: SUHU DAN CUACA
# =========================================================
st.subheader("1. Analisis Faktor Lingkungan: Suhu & Cuaca")

col_a, col_b = st.columns(2)

with col_a:
    fig, ax = plt.subplots(figsize=(10, 6))

    sns.regplot(
        data=main_df,
        x="temp",
        y="cnt",
        scatter_kws={"alpha": 0.3},
        line_kws={"color": "red"},
        ax=ax
    )

    ax.set_title("Tren Linear Suhu terhadap Penyewaan")
    ax.set_xlabel("Suhu")
    ax.set_ylabel("Jumlah Penyewaan")

    st.pyplot(fig)

with col_b:
    fig, ax = plt.subplots(figsize=(10, 6))

    sns.boxplot(
        data=main_df,
        x="weathersit",
        y="cnt",
        hue="weathersit",
        palette="viridis",
        legend=False,
        ax=ax
    )

    ax.set_title("Distribusi Penyewaan per Kondisi Cuaca")
    ax.set_xlabel("Kondisi Cuaca")
    ax.set_ylabel("Jumlah Penyewaan")

    st.pyplot(fig)

# =========================================================
# VISUALISASI 2: PERFORMA MUSIMAN
# =========================================================
st.subheader("2. Performa Penyewaan Berdasarkan Musim")

if season_rent_df.empty:
    st.warning("Data season kosong. Chart tidak bisa ditampilkan.")
else:
    fig, ax = plt.subplots(figsize=(12, 5))

    sns.barplot(
        data=season_rent_df,
        x="season",
        y="cnt",
        hue="season",
        palette="coolwarm",
        legend=False,
        ax=ax
    )

    ax.set_title("Rata-rata Penyewaan per Musim")
    ax.set_xlabel("Musim")
    ax.set_ylabel("Rata-rata Penyewaan")

    st.pyplot(fig)

# =========================================================
# VISUALISASI 3: DINAMIKA HARIAN PER MUSIM
# =========================================================
st.subheader("3. Dinamika Harian di Setiap Musim")

if daily_season_df.empty:
    st.warning("Data harian per musim kosong. Chart tidak bisa ditampilkan.")
else:
    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
        data=daily_season_df,
        x="season",
        y="cnt",
        hue="day",
        palette="magma",
        ax=ax
    )

    ax.set_title("Rata-rata Penyewaan Harian per Musim")
    ax.set_xlabel("Musim")
    ax.set_ylabel("Rata-rata Penyewaan")
    ax.legend(title="Hari", bbox_to_anchor=(1.05, 1), loc="upper left")

    st.pyplot(fig)

# =========================================================
# INSIGHT DAN KESIMPULAN
# =========================================================
st.markdown("---")

with st.expander("Lihat Insight & Kesimpulan"):
    st.markdown("""
    ### Ringkasan Insight Utama

    * **Sinergi Cuaca & Suhu**: Suhu hangat cenderung meningkatkan jumlah penyewaan sepeda, tetapi cuaca buruk dapat menurunkan permintaan.
    * **Performa Musiman**: Musim dengan rata-rata penyewaan tertinggi dapat dijadikan fokus strategi operasional.
    * **Dinamika Harian**: Pola penyewaan dapat berubah berdasarkan hari dan musim.

    ### Rekomendasi Action Item

    * **Maintenance & Stok**: Fokuskan perawatan unit sebelum memasuki musim dengan permintaan tinggi.
    * **Strategi Marketing**: Berikan promo pada musim dengan penyewaan rendah.
    * **Logistik**: Pastikan distribusi sepeda menyesuaikan pola penggunaan harian.
    """)

st.caption("Copyright (c) Lutfi Agisna 2026")