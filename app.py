import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Güvenlik Ayarları (Üretim aşamasında gizli tutulmalıdır)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'lokal_gelistirici_anahtari_123')

# GitHub portföyünde profesyonel durması için hazırlanmış örnek B2B veri tabanı (Mock Data)
MOCK_LEADS = [
    {
        "id": 1, 
        "isletme_adi": "Zirve Tesisat & Yapı", 
        "telefon": "555-0192", 
        "durum": "Web Sitesi Yok (Mobil Uyumsuz)", 
        "potansiyel": "Yüksek Kazanç"
    },
    {
        "id": 2, 
        "isletme_adi": "Merkez Kafe & Restoran", 
        "telefon": "555-0481", 
        "durum": "Google Harita Puanı Düşük (3.2)", 
        "potansiyel": "İtibar Yönetimi Gerekli"
    },
    {
        "id": 3, 
        "isletme_adi": "Yeşil Peyzaj Mimarlık", 
        "telefon": "555-0732", 
        "durum": "Sosyal Medya Bağlantıları Kırık", 
        "potansiyel": "Aylık Danışmanlık"
    }
]

@app.route('/')
def dashboard():
    # Kullanıcının tarayıcıda göreceği HTML ve JavaScript ön yüzü
    return """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>LeadsMap Pro | Elit B2B Panel</title>
        <style>
            /* Elit Dark Mode Temel Stilleri */
            body {
                font-family: 'Inter', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
                padding: 40px;
                background-color: #121212; /* Çok Koyu Gri (Zift Siyahı Değil) */
                color: #e0e0e0; /* Açık Gri Yazı */
                margin: 0;
            }
            .container {
                max-width: 900px;
                margin: 0 auto;
                background: #1e1e1e; /* Hafif Koyu Panel Rengi */
                padding: 40px;
                border-radius: 16px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.5); /* Derinlik hissi için gölge */
                border: 1px solid #333; /* Hafif belirgin sınır */
            }
            /* Başlık ve Metin Stilleri */
            h2 { 
                color: #ffffff; 
                margin-top: 0; 
                font-size: 28px;
                font-weight: 700;
                letter-spacing: -0.5px;
            }
            h2 span { color: #0070f3; } /* LeadsMap kısmını renklendir */
            p { 
                color: #a0a0a0; 
                font-size: 16px; 
                line-height: 1.6;
                margin-bottom: 30px;
            }
            /* Elit Buton Stili */
            button {
                padding: 14px 28px;
                background-color: #0070f3; /* Canlı Mavi */
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: 600;
                font-size: 16px;
                cursor: pointer;
                transition: all 0.2s ease;
                box-shadow: 0 4px 14px rgba(0, 112, 243, 0.3);
            }
            button:hover { 
                background-color: #0051b3; 
                transform: translateY(-1px); /* Hafif yukarı kalkma efekti */
                box-shadow: 0 6px 20px rgba(0, 112, 243, 0.4);
            }
            button:active { transform: translateY(1px); }
            /* Liste ve Kart Stilleri */
            ul { list-style: none; padding: 0; margin-top: 35px; }
            li {
                background: #252525; /* Kart Arka Planı */
                padding: 20px;
                margin-bottom: 16px;
                border-radius: 8px;
                border: 1px solid #333;
                display: flex;
                justify-content: space-between;
                align-items: center;
                transition: border-color 0.2s ease;
            }
            li:hover {
                border-color: #0070f3; /* Kartın üzerine gelince mavi sınır */
            }
            .lead-info strong {
                color: #ffffff;
                font-size: 18px;
            }
            .lead-info small {
                color: #aaaaaa;
                font-size: 14px;
                display: block;
                margin-top: 4px;
            }
            /* Elit Rozet (Badge) Stilleri */
            .badge {
                padding: 6px 12px;
                border-radius: 20px;
                font-size: 12px;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            .badge-high {
                background: rgba(0, 112, 243, 0.15); /* Şeffaf Mavi Arka Plan */
                color: #0070f3;
                border: 1px solid rgba(0, 112, 243, 0.3);
            }
            .badge-rep {
                background: rgba(255, 193, 7, 0.15); /* Şeffaf Sarı Arka Plan */
                color: #ffc107;
                border: 1px solid rgba(255, 193, 7, 0.3);
            }
            .badge-mid {
                background: rgba(158, 158, 158, 0.15); /* Şeffaf Gri Arka Plan */
                color: #9e9e9e;
                border: 1px solid rgba(158, 158, 158, 0.3);
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>🗺️ <span>LeadsMap</span> Pro Panel</h2>
            <p>Bölgendeki dijital potansiyeli yüksek B2B fırsatlarını anında tara. Ajansın için en kaliteli ön-nitelikli 'lead'leri yapay zeka destekli analizimizle bul.</p>
            <button onclick="fetchLeads()">Bölgeyi Derinlemesine Tara</button>
            
            <ul id="leads-list"></ul>
        </div>

        <script>
            function fetchLeads() {
                const list = document.getElementById('leads-list');
                list.innerHTML = '<li style="justify-content: center; color: #888;">Analiz yapılıyor, lütfen bekleyin...</li>';
                
                fetch('/api/leads')
                    .then(res => res.json())
                    .then(data => {
                        list.innerHTML = '';
                        data.forEach(lead => {
                            // Potansiyel tipine göre rozet sınıfını belirle
                            let badgeClass = 'badge-mid';
                            if (lead.potansiyel === 'Yüksek') badgeClass = 'badge-high';
                            if (lead.potansiyel === 'Repütasyon') badgeClass = 'badge-rep';

                            list.innerHTML += `
                                <li>
                                    <div class="lead-info">
                                        <strong>${lead.isletme_adi}</strong>
                                        <small>Kritik Eksik: ${lead.durum} | İletişim: ${lead.telefon}</small>
                                    </div>
                                    <span class="badge ${badgeClass}">${lead.potansiyel} Potansiyel</span>
                                </li>
                            `;
                        });
                    })
                    .catch(err => {
                        list.innerHTML = '<li style="border-color: #f44336; color: #f44336; justify-content: center;">Tarama sırasında teknik bir hata oluştu!</li>';
                    });
            }
        </script>
    </body>
    </html>
    """

@app.route('/api/leads', methods=['GET'])
def get_leads():
    """Ön yüze (Frontend) JSON formatında potansiyel müşteri verisi sağlar."""
    return jsonify(MOCK_LEADS)

@app.route('/api/checkout', methods=['POST'])
def create_checkout_session():
    """SaaS modeli için Stripe API entegrasyon rotası şeması."""
    try:
        # Gelecekte buraya gerçek Stripe checkout session kodları eklenebilir.
        return jsonify({'status': 'success', 'message': 'Ödeme ağ geçidi aktif.'})
    except Exception as e:
        return jsonify(error=str(e)), 403

if __name__ == '__main__':
    # Lokal geliştirme modunda projeyi başlatıyoruz
    app.run(debug=True, port=5000)