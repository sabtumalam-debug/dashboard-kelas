import streamlit as st
import pandas as pd
import plotly.express as px

# Setup Halaman
st.set_page_config(page_title="Dashboard Rapor 2C", page_icon="🚀", layout="wide")

# CSS Custom Biar Tampilan Makin Kece & Clean
st.markdown("""
<style>
    .main {background-color: #f8fafc;}
    h1 {color: #0f172a; font-weight: 800;}
    .metric-card {
        background: white; padding: 20px; border-radius: 15px; 
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1); text-align: center;
    }
    .metric-value {font-size: 2.5rem; font-weight: 800; color: #3b82f6;}
    .metric-title {color: #64748b; font-size: 1rem; text-transform: uppercase;}
</style>
""", unsafe_allow_html=True)

st.title("🚀 Dashboard Rapor Kelas 2C Gokil Abis!")
st.markdown("*Welcome back*, Wali Kelas Kece! 😎 Di sini tempatnya mantau progres anak-anak dengan gampang, sat-set, dan *eye-catching*.")

# Load Data dari Google Sheets tadi
@st.cache_data
def load_data():
    # URL CSV Export dari Google Sheets di atas
    url = "https://docs.google.com/spreadsheets/d/1gxwl77blx7QPyig-wJopNG9phiJLtXbTdh4s8guOupg/export?format=csv"
    return pd.read_csv(url)

df = load_data()

# --- TOP METRICS (Highlight Kelas) ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="metric-card"><div class="metric-title">👨‍🎓 Total Siswa</div><div class="metric-value">{len(df)}</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><div class="metric-title">⭐ Rata-Rata Kelas</div><div class="metric-value">{df["Rata Gabungan"].mean():.2f}</div></div>', unsafe_allow_html=True)
with col3:
    naik = len(df[df['Trend'].str.contains('Naik|Meningkat|Signifikan', na=False)])
    st.markdown(f'<div class="metric-card"><div class="metric-title">📈 Progres Naik</div><div class="metric-value" style="color: #10b981;">{naik}</div></div>', unsafe_allow_html=True)
with col4:
    turun = len(df[df['Trend'].str.contains('Turun|Menurun', na=False)])
    st.markdown(f'<div class="metric-card"><div class="metric-title">📉 Perlu Perhatian</div><div class="metric-value" style="color: #ef4444;">{turun}</div></div>', unsafe_allow_html=True)

st.divider()

# --- TAB INTERAKTIF ---
tab1, tab2, tab3 = st.tabs(["🌟 Profil Siswa (Rapor)", "📊 Analisa Kelas", "📋 Database Lengkap"])

# Tab 1: Profil Individu
with tab1:
    st.subheader("🔍 Kepoin Nilai Anak-anak")
    pilih_siswa = st.selectbox("Ketik & Pilih Nama Siswa:", df['Nama'].tolist())
    
    siswa_data = df[df['Nama'] == pilih_siswa].iloc[0]
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Peringkat Kelas", f"#{siswa_data['Rank Akhir']}")
    c2.metric("Rata-rata Gabungan", siswa_data['Rata Gabungan'])
    c3.metric("Predikat", siswa_data['Predikat'])
    c4.metric("Kehadiran", siswa_data['% Hadir'])
    
    st.info(f"**💬 Pesan Spesial Wali Kelas:** {siswa_data['Pesan']}")
    
    # Chart Nilai Mapel pakai Plotly yang interaktif
    st.markdown("### 📈 Grafik Perbandingan Nilai (Smt 1 vs Smt 2)")
    subjects = ["Akidah-Akhlak", "Bhs Indonesia", "Bhs Inggris", "Bhs Arab", "Fikih", "TIK", "IPA", "IPS", "Matematika", "PJOK"]
    s1_vals = [siswa_data[f"{sub} S1"] for sub in subjects]
    s2_vals = [siswa_data[f"{sub} S2"] for sub in subjects]
    
    plot_df = pd.DataFrame({
        'Mapel': subjects * 2,
        'Nilai': s1_vals + s2_vals,
        'Semester': ['Semester 1']*len(subjects) + ['Semester 2']*len(subjects)
    })
    
    fig = px.bar(plot_df, x='Mapel', y='Nilai', color='Semester', barmode='group', 
                 color_discrete_sequence=['#94a3b8', '#3b82f6'], text_auto=True)
    fig.update_layout(hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

# Tab 2: Leaderboard & Distribusi
with tab2:
    st.subheader("🔥 Top 5 Leaderboard Kelas")
    top5 = df.sort_values(by='Rata Gabungan', ascending=False).head(5)[['Nama', 'Rata Gabungan', 'Predikat', 'Trend']]
    st.dataframe(top5, use_container_width=True, hide_index=True)

# Tab 3: Full Filter
with tab3:
    st.subheader("📋 Filter Data Suka-Suka")
    st.dataframe(df[['Nama', 'Rank Akhir', 'Rata S1', 'Rata S2', 'Rata Gabungan', 'Kategori', 'Trend', '% Hadir']], 
                 use_container_width=True, hide_index=True)