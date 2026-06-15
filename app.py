import streamlit as st
import google.generativeai as genai

# 1. Mengatur Tampilan Halaman Web
st.set_page_config(page_title="Rangkum Kilat", page_icon="📝", layout="centered")

st.title("📝 AI Rangkum Kilat")
st.caption("AI RK - Mengubah teks panjang menjadi poin penting dalam hitungan detik.")

# 2. Membuat Sidebar untuk Input API Key
st.sidebar.header("Pengaturan")
api_key = st.sidebar.text_input("Masukkan Gemini API Key Anda:", type="password")
st.sidebar.markdown("[Dapatkan API Key Gratis di Sini](https://aistudio.google.com/)")

# 3. Memeriksa Apakah API Key Sudah Diisi
if api_key:
    # Mengaktifkan koneksi ke AI Google menggunakan key dari user
    genai.configure(api_key=api_key)
    
    # Membuat kotak input teks panjang di halaman utama
    user_text = st.text_area("Tempelkan teks panjang Anda di sini (artikel, berita, atau catatan rapat):", height=250)
    
    # Membuat tombol untuk mengeksekusi perintah
    if st.button("Mulai Merangkum ✨", type="primary"):
        if not user_text.strip():
            st.warning("Silakan masukkan teks terlebih dahulu sebelum merangkum.")
        else:
            # Menampilkan animasi loading (loading spinner)
            with st.spinner("AI sedang membaca dan menganalisis teks Anda..."):
                try:
                    # Memilih model AI yang cepat dan hemat resource (Gemini 3.5 Flash)
                    model = genai.GenerativeModel('gemini-3.5-flash')
                    
                    # Membuat instruksi spesifik (System Prompt) untuk AI
                    prompt = f"""
                    Anda adalah seorang asisten ahli pembuat ringkasan eksekutif.
                    Tugas Anda adalah membaca teks di bawah ini dan merangkumnya menjadi poin-poin (bullet points) yang sangat padat, jelas, dan informatif dalam Bahasa Indonesia.
                    
                    Aturan ringkasan:
                    1. Tulis dalam bentuk poin-poin tebal (bullet points).
                    2. Ambil hanya fakta dan data penting.
                    3. Jangan bertele-tele.
                    
                    Teks yang harus dirangkum:
                    {user_text}
                    """
                    
                    # Mengirim teks ke server Google Gemini dan menerima hasilnya
                    response = model.generate_content(prompt)
                    
                    # Menampilkan hasil rangkuman di layar web
                    st.success("Rangkuman Selesai!")
                    st.subheader("Hasil Analisis AI:")
                    st.write(response.text)
                    
                except Exception as e:
                    st.error(f"Terjadi kesalahan pada sistem: {e}")
else:
    # Tampilan yang muncul jika pengguna belum memasukkan API Key
    st.info("Silakan masukkan Gemini API Key Anda di sidebar sebelah kiri untuk mengaktifkan aplikasi ini.")