import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# ============================================================
# KONFIGURASI HALAMAN
# ============================================================
st.set_page_config(
    page_title="Melaju Menuju Masa Depan | EV Indonesia",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# PALET WARNA (sesuai brief)
# ============================================================
GREEN = "#2E7D32"
BLUE = "#1565C0"
DARK = "#37474F"
LIGHT_BG = "#F4F6F7"
ACCENT_ORANGE = "#F9A825"  # untuk highlight/garis putus-putus subsidi

# ============================================================
# CSS GLOBAL
# ============================================================
st.markdown(f"""
<style>
    .main {{
        background-color: {LIGHT_BG};
    }}
    h1, h2, h3 {{
        color: {DARK};
        font-family: 'Segoe UI', sans-serif;
    }}
    .hero-title {{
        font-size: 2.6rem;
        font-weight: 800;
        color: {DARK};
        line-height: 1.2;
    }}
    .hero-sub {{
        font-size: 1.1rem;
        color: {BLUE};
        font-weight: 500;
    }}
    .metric-card {{
        background: white;
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        box-shadow: 0 2px 10px rgba(0,0,0,0.06);
        border-left: 6px solid {GREEN};
    }}
    .metric-card-blue {{
        border-left: 6px solid {BLUE};
    }}
    .metric-card-orange {{
        border-left: 6px solid {ACCENT_ORANGE};
    }}
    .metric-value {{
        font-size: 2rem;
        font-weight: 800;
        color: {DARK};
    }}
    .metric-label {{
        font-size: 0.9rem;
        color: #607D8B;
    }}
    .section-tag {{
        display: inline-block;
        background: {GREEN};
        color: white;
        padding: 4px 14px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }}
    .section-tag-blue {{ background: {BLUE}; }}
    .section-tag-dark {{ background: {DARK}; }}
    .section-tag-orange {{ background: {ACCENT_ORANGE}; }}
    .challenge-card {{
        background: white;
        border-radius: 12px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 0.8rem;
        box-shadow: 0 1px 6px rgba(0,0,0,0.05);
        border-top: 4px solid {DARK};
    }}
    .quote-box {{
        background: linear-gradient(135deg, {GREEN}, {BLUE});
        color: white;
        padding: 2rem;
        border-radius: 16px;
        text-align: center;
        font-size: 1.4rem;
        font-weight: 600;
        font-style: italic;
        margin-top: 1rem;
    }}
    .roadmap-year {{
        background: {DARK};
        color: white;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: 700;
        display: inline-block;
        margin-bottom: 0.5rem;
    }}
    .source-box {{
        background: white;
        border-radius: 10px;
        padding: 1rem 1.3rem;
        font-size: 0.85rem;
        color: #555;
        border: 1px solid #ddd;
    }}
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA
# ============================================================

# Tren penjualan EV tahunan (poin c)
df_tren = pd.DataFrame({
    "Tahun": [2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020,
              2021, 2022, 2023, 2024, 2025],
    "Penjualan_EV": [2, 0, 2, 2, 0, 0, 27, 2, 91, 363,
                      761, 11079, 17160, 49150, 115300]
})
df_tren["Periode"] = df_tren["Tahun"].apply(lambda x: "Pasca-Subsidi (2023+)" if x >= 2023 else "Sebelum Subsidi")

# Data Q1 perbandingan (poin a & b)
q1_data = pd.DataFrame({
    "Periode": ["Q1 2024", "Q1 2025"],
    "Unit": [19260, 27616]
})

# Pangsa pasar EV vs non-EV (poin g)
pie_data = pd.DataFrame({
    "Kategori": ["EV", "Non-EV"],
    "Persentase": [18, 82]
})

# Pangsa merek Cina (poin e)
brand_data = pd.DataFrame({
    "Asal": ["Merek Cina (BYD, Wuling, Chery, dll)", "Merek Lainnya"],
    "Persentase": [75, 25]
})

# Roadmap (poin m)
roadmap = [
    {"tahun": "2025", "judul": "Pertumbuhan Pasar & Insentif",
     "isi": "Pertumbuhan penjualan EV dan perluasan insentif pemerintah (PPN & PPnBM)."},
    {"tahun": "2026", "judul": "Pabrik Baterai Indonesia–CATL",
     "isi": "Operasional pabrik baterai EV hasil kerja sama Indonesia–CATL di Jawa Barat."},
    {"tahun": "2027", "judul": "Penguatan Ekosistem Nasional",
     "isi": "Penguatan ekosistem baterai dan manufaktur EV nasional."},
    {"tahun": "2030", "judul": "Indonesia jadi Hub EV ASEAN",
     "isi": "Target produksi 600.000–2,45 juta mobil listrik per tahun; Indonesia menjadi pusat industri EV & baterai di ASEAN."},
]

# Tantangan (poin i-l)
tantangan = [
    {"judul": "🔌 Infrastruktur", "isi": "Jumlah charging station (SPKLU) belum merata; banyak daerah belum memiliki SPKLU."},
    {"judul": "💰 Harga Kendaraan", "isi": "Harga EV masih relatif lebih tinggi dibanding kendaraan non-EV, meski selisihnya mulai menurun."},
    {"judul": "🔋 Jarak Tempuh & Pengisian Daya", "isi": "Masih menjadi kekhawatiran utama calon pengguna EV (range anxiety)."},
    {"judul": "⛏️ Dampak Lingkungan Industri Nikel", "isi": "Pertambangan nikel mendukung industri baterai, namun menimbulkan tantangan lingkungan & keberlanjutan."},
]

# Faktor pendorong (poin d)
faktor = [
    "Insentif PPN dan PPnBM",
    "Masuknya merek EV baru",
    "Harga EV semakin kompetitif",
    "Dukungan pemerintah terhadap industri baterai nasional",
]

# Lokasi SPKLU berdasarkan data resmi PLN per wilayah (Maret 2025)
# Sumber: PLN — total 3.529 unit di 2.400 titik se-Indonesia
spklu_map = pd.DataFrame({
    "Wilayah": ["Jawa", "Sumatra", "Bali", "Kalimantan", "Sulawesi", "Maluku & Papua"],
    "lat": [-7.1510, -0.5897, -8.4095, 0.5387, -2.5489, -4.2699],
    "lon": [110.1403, 101.3431, 115.1889, 116.4194, 121.0794, 138.0804],
    "Jumlah_SPKLU": [2448, 431, 166, 215, 145, 26]
})

# ============================================================
# SIDEBAR - FILTER INTERAKTIF
# ============================================================
with st.sidebar:
    st.markdown(f"<h2 style='color:{GREEN};'>⚡ Filter Dashboard</h2>", unsafe_allow_html=True)
    st.markdown("---")

    tahun_range = st.slider(
        "Rentang Tahun (Tren Penjualan)",
        min_value=2011, max_value=2025, value=(2011, 2025)
    )

    tampilkan_subsidi = st.checkbox("Tandai titik mulai subsidi (2023)", value=True)

    st.markdown("---")
    st.markdown("**Navigasi Cepat**")
    st.markdown("""
    - 🏠 Hook & Ringkasan
    - 📈 Perkembangan EV
    - 🔍 Tren Saat Ini
    - 🗺️ Infrastruktur SPKLU
    - ⚠️ Tantangan
    - 🚀 Roadmap 2030
    - 📚 Sumber Data
    """)

    st.markdown("---")
    st.caption("Dashboard interaktif — versi web dari infografis statis 'Melaju Menuju Masa Depan'. Gunakan filter di atas untuk eksplorasi data tren penjualan EV.")

# ============================================================
# HERO / HOOK SECTION
# ============================================================
st.markdown(f"""
<div class="hero-title">⚡ Melaju Menuju Masa Depan</div>
<div class="hero-sub">Perkembangan, Tren, dan Tantangan Kendaraan Listrik di Indonesia</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">PERTUMBUHAN Q1 2025 (YoY)</div>
        <div class="metric-value">+43,4%</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="metric-card metric-card-blue">
        <div class="metric-label">PENJUALAN EV Q1 2025</div>
        <div class="metric-value">27.616 unit</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="metric-card metric-card-orange">
        <div class="metric-label">PANGSA PASAR EV 2025</div>
        <div class="metric-value">~18%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Grafik batang Q1 vs Q1 (poin a & b)
fig_q1 = go.Figure()
fig_q1.add_trace(go.Bar(
    x=q1_data["Periode"], y=q1_data["Unit"],
    marker_color=[BLUE, GREEN],
    text=[f"{v:,}".replace(",", ".") for v in q1_data["Unit"]],
    textposition="outside",
    width=0.5
))
fig_q1.add_annotation(
    x=0.5, y=max(q1_data["Unit"]) * 1.18,
    text="<b>▲ 43,4%</b>", showarrow=False,
    font=dict(size=20, color=GREEN)
)
fig_q1.update_layout(
    title="Penjualan EV Indonesia: Q1 2024 vs Q1 2025",
    yaxis_title="Unit Terjual",
    plot_bgcolor="white", paper_bgcolor="white",
    height=380, showlegend=False,
    font=dict(color=DARK)
)
st.plotly_chart(fig_q1, use_container_width=True)

st.markdown("---")

# ============================================================
# BAGIAN 1: PERKEMBANGAN KENDARAAN LISTRIK
# ============================================================
st.markdown('<span class="section-tag">PERKEMBANGAN</span>', unsafe_allow_html=True)
st.markdown("## Perkembangan Kendaraan Listrik di Indonesia")

df_filtered = df_tren[(df_tren["Tahun"] >= tahun_range[0]) & (df_tren["Tahun"] <= tahun_range[1])]

fig_tren = go.Figure()
fig_tren.add_trace(go.Scatter(
    x=df_filtered["Tahun"], y=df_filtered["Penjualan_EV"],
    mode="lines+markers",
    line=dict(color=GREEN, width=3),
    marker=dict(size=8, color=GREEN),
    name="Penjualan EV",
    fill="tozeroy", fillcolor="rgba(46,125,50,0.1)"
))

if tampilkan_subsidi and tahun_range[0] <= 2023 <= tahun_range[1]:
    fig_tren.add_vline(
        x=2023, line_width=2, line_dash="dash", line_color=ACCENT_ORANGE,
    )
    fig_tren.add_annotation(
        x=2023, y=max(df_filtered["Penjualan_EV"]) * 0.9,
        text="<b>Subsidi EV mulai diberlakukan</b>",
        showarrow=True, arrowhead=2, ax=60, ay=-40,
        font=dict(color=ACCENT_ORANGE, size=12)
    )

fig_tren.update_layout(
    title="Tren Penjualan EV Indonesia (2011–2025)",
    xaxis_title="Tahun", yaxis_title="Unit Terjual",
    plot_bgcolor="white", paper_bgcolor="white",
    height=450, font=dict(color=DARK)
)
st.plotly_chart(fig_tren, use_container_width=True)

st.info("📌 **Insight:** Tahun 2011–2021 penjualan EV masih sangat rendah (di bawah 1.000 unit/tahun). Sejak 2022 mulai terjadi lonjakan signifikan, dan momentum semakin kuat pasca pemberian subsidi pemerintah pada 2023.")

with st.expander("📊 Lihat data lengkap tren penjualan EV per tahun"):
    st.dataframe(df_filtered[["Tahun", "Penjualan_EV", "Periode"]], use_container_width=True, hide_index=True)

st.markdown("### 🚀 Faktor Pendorong Kenaikan Penjualan EV")
fcols = st.columns(4)
icons = ["💸", "🚗", "📉", "🔋"]
for i, (col, f) in enumerate(zip(fcols, faktor)):
    with col:
        st.markdown(f"""
        <div class="challenge-card" style="text-align:center; border-top-color:{GREEN};">
            <div style="font-size:1.8rem;">{icons[i]}</div>
            <div style="font-size:0.85rem; font-weight:600; margin-top:0.5rem;">{f}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# BAGIAN 2: TREN KENDARAAN LISTRIK SAAT INI
# ============================================================
st.markdown('<span class="section-tag section-tag-blue">TREN SAAT INI</span>', unsafe_allow_html=True)
st.markdown("## Tren Kendaraan Listrik Saat Ini")

tcol1, tcol2 = st.columns(2)

with tcol1:
    st.markdown("#### 🇨🇳 Dominasi Merek Asal Cina")
    fig_brand = px.pie(
        brand_data, names="Asal", values="Persentase",
        color="Asal",
        color_discrete_map={
            "Merek Cina (BYD, Wuling, Chery, dll)": BLUE,
            "Merek Lainnya": "#B0BEC5"
        },
        hole=0.45
    )
    fig_brand.update_traces(textinfo="percent+label", textfont_size=12)
    fig_brand.update_layout(height=380, showlegend=False, paper_bgcolor="white",
                             font=dict(color=DARK))
    st.plotly_chart(fig_brand, use_container_width=True)
    st.caption("Lebih dari 75% penjualan mobil listrik Indonesia berasal dari produsen Cina: **BYD, Wuling, Chery, VinFast.**")

with tcol2:
    st.markdown("#### 📊 Pangsa Pasar EV vs Non-EV (2025)")
    fig_pie = px.pie(
        pie_data, names="Kategori", values="Persentase",
        color="Kategori",
        color_discrete_map={"EV": GREEN, "Non-EV": "#CFD8DC"},
        hole=0.45
    )
    fig_pie.update_traces(textinfo="percent+label", textfont_size=13)
    fig_pie.update_layout(height=380, showlegend=False, paper_bgcolor="white",
                           font=dict(color=DARK))
    st.plotly_chart(fig_pie, use_container_width=True)
    st.caption("EV mencapai **~18%** dari total penjualan kendaraan baru 2025 — sedikit di atas rata-rata ASEAN (**17%**).")

st.markdown("<br>", unsafe_allow_html=True)
st.success("✅ **Harga EV semakin terjangkau** dibanding beberapa tahun sebelumnya, didorong oleh kompetisi antar-merek dan skala produksi yang meningkat.")

st.markdown("---")

# ============================================================
# BAGIAN 3: INFRASTRUKTUR SPKLU (PETA)
# ============================================================
st.markdown('<span class="section-tag section-tag-dark">INFRASTRUKTUR</span>', unsafe_allow_html=True)
st.markdown("## Peta Persebaran Infrastruktur Pengisian Daya (SPKLU)")

map_col, fact_col = st.columns([2, 1])

with map_col:
    fig_map = px.scatter_geo(
        spklu_map,
        lat="lat", lon="lon",
        size="Jumlah_SPKLU",
        hover_name="Wilayah",
        hover_data={"Jumlah_SPKLU": True, "lat": False, "lon": False},
        color="Jumlah_SPKLU",
        color_continuous_scale=[[0, "#B2DFDB"], [1, GREEN]],
        projection="natural earth",
        scope="asia",
    )
    fig_map.update_geos(
        center=dict(lat=-2.5, lon=118),
        lataxis_range=[-12, 8], lonaxis_range=[94, 142],
        showland=True, landcolor="#ECEFF1",
        showocean=True, oceancolor="#E3F2FD",
        showcountries=True, countrycolor="white"
    )
    fig_map.update_layout(height=450, margin=dict(l=0, r=0, t=20, b=0),
                           coloraxis_colorbar_title="Jumlah SPKLU")
    st.plotly_chart(fig_map, use_container_width=True)
    st.caption("📍 Sumber: PLN, data per Maret 2025 — total 3.529 unit SPKLU di 2.400 titik se-Indonesia. Ukuran titik merepresentasikan jumlah SPKLU per wilayah.")

with fact_col:
    st.markdown("#### 📍 Fakta Infrastruktur")
    st.markdown("""
    <div class="challenge-card">✅ Pengembangan SPKLU terus dilakukan di berbagai wilayah.</div>
    <div class="challenge-card">✅ Infrastruktur menjadi fokus utama pemerintah dan PLN.</div>
    <div class="challenge-card">✅ Teknologi <i>ultra-fast charging</i> mulai masuk ke Indonesia.</div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# BAGIAN 4: TANTANGAN
# ============================================================
st.markdown('<span class="section-tag section-tag-orange">TANTANGAN</span>', unsafe_allow_html=True)
st.markdown("## Tantangan yang Masih Dihadapi")

tab1, tab2, tab3, tab4 = st.tabs([t["judul"] for t in tantangan])
for tab, t in zip([tab1, tab2, tab3, tab4], tantangan):
    with tab:
        st.markdown(f"""
        <div class="challenge-card" style="border-top-color:{ACCENT_ORANGE};">
            <p style="font-size:1.05rem; margin:0;">{t['isi']}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# BAGIAN 5: ROADMAP MASA DEPAN
# ============================================================
st.markdown('<span class="section-tag">MASA DEPAN</span>', unsafe_allow_html=True)
st.markdown("## Roadmap Kendaraan Listrik Indonesia (2025 → 2030)")

rcols = st.columns(4)
colors_roadmap = [GREEN, BLUE, DARK, ACCENT_ORANGE]
for col, r, c in zip(rcols, roadmap, colors_roadmap):
    with col:
        st.markdown(f"""
        <div class="challenge-card" style="border-top-color:{c}; min-height:200px;">
            <div class="roadmap-year" style="background:{c};">{r['tahun']}</div>
            <p style="font-weight:700; margin-bottom:0.3rem;">{r['judul']}</p>
            <p style="font-size:0.85rem; color:#555;">{r['isi']}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f"""
<div class="quote-box">
"EV bukan sekadar kendaraan masa depan, tetapi bagian dari transformasi energi dan industri Indonesia."
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# SUMBER DATA
# ============================================================
st.markdown("## 📚 Sumber Data")
st.markdown(f"""
<div class="source-box">
<b>PwC Indonesia.</b> (2025, November 25). <i>Indonesia's EV market grew by 49%.</i><br>
<a href="https://www.pwc.com/id/en/media-centre/press-release/2025/english/indonesia-ev-market-grew-by-49.html" target="_blank">pwc.com/id — Indonesia's EV market grew by 49%</a>
<br><br>
<b>PwC Indonesia.</b> (2025, June 17). <i>Indonesia's EV market shows strong growth despite broader industry challenges.</i><br>
<a href="https://www.pwc.com/id/en/media-centre/press-release/2025/english/indonesias-ev-market-shows-strong-growth-despite-broader-industry-challenges.html" target="_blank">pwc.com/id — strong growth despite challenges</a>
<br><br>
<b>PT PLN (Persero).</b> (2025, Maret 11). <i>Animo Pemudik Diprediksi Meningkat, PLN Siapkan 1.000 Unit SPKLU di Jalur Trans Jawa-Sumatra.</i> (data sebaran SPKLU per wilayah)<br>
<a href="https://web.pln.co.id/cms/media/siaran-pers" target="_blank">web.pln.co.id/cms/media/siaran-pers</a>
</div>
""", unsafe_allow_html=True)

st.caption("Dashboard ini merupakan versi interaktif dari infografis statis 'Melaju Menuju Masa Depan: Perkembangan, Tren, dan Tantangan Kendaraan Listrik di Indonesia' — dibuat untuk SIC SATRIA DATA 2026.")
