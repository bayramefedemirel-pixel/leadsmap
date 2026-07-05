# 🗺️ LeadsMap Pro

LeadsMap Pro, dijital pazarlama ajansları, SEO uzmanları ve serbest çalışan danışmanlar için geliştirilmiş, belirli bir bölgedeki yerel işletmelerin dijital eksikliklerini analiz eden elit bir **Mikro-B2B SaaS** altyapısıdır. 

Uygulama, işletmelerin web sitesi eksikliklerini, Google Harita puan kritikliğini ve sosyal medya yönetim açıklarını tespit ederek bunları ajanslar için nitelikli birer satış fırsatına dönüştürür.

---

## ✨ Özellikler

- **Elit Dark Mode Arayüzü:** Gece modu odaklı, modern ve göz yormayan profesyonel SaaS tasarımı.
- **Hafif ve Hızlı Backend:** Flask mimarisi üzerine kurulu, minimum kaynak tüketen optimize edilmiş API rotaları.
- **Dinamik Veri Listeleme (SPA):** Sayfa yenilenmeden arka planla (Backend) anlık haberleşen dinamik JavaScript Fetch mimarisi.
- **Gelişmiş Rozet Sistemi:** Potansiyel müşteri durumuna göre dinamik renklenen durum göstergeleri (Yüksek, Orta, Repütasyon).
- **SaaS monetization Hazırlığı:** Gelecekteki Stripe ödeme entegrasyonları için hazır yapılandırılmış güvenli backend rotaları.

---

## 🛠️ Kullanılan Teknolojiler

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3 (Modern Flexbox & Dark Mode entegrasyonu), Vanilla JavaScript (Fetch API)

---

## 🚀 Kurulum ve Çalıştırma


Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki komutları sırasıyla terminalinizde çalıştırabilirsiniz:

```bash
# 1. Depoyu Klonlayın
git clone [https://github.com/bayramefedemirel-pixel/LeadsMap.git](https://github.com/bayramefedemirel-pixel/LeadsMap.git)
cd LeadsMap

# 2. Sanal Ortam Oluşturun ve Aktif Edin (Windows için)
python -m venv venv
venv\Scripts\activate

# macOS / Linux kullanıyorsanız aktif etmek için üstteki yerine bunu yazın:
# source venv/bin/activate

# 3. Bağımlılıkları Yükleyin
pip install -r requirements.txt

# 4. Uygulamayı Başlatın
python app.py
