# SSE-Server-Sent-Events
Server-Sent Events (SSE) mimarisini anlatan, FastAPI ve Vanilla JS tabanlı canlı veri akışı demosu ve sunumu.

# Server-Sent Events (SSE) Live Data Demo 🚀

Bu depo, web uygulamalarında gerçek zamanlı ve tek yönlü veri akışını sağlayan **Server-Sent Events (SSE)** mimarisini uygulamalı olarak anlatmak için hazırlanmış bir sunum ve demo projesidir. 

Marmara Üniversitesi Bilgisayar Mühendisliği bölümündeki web mimarileri sunumu kapsamında, geleneksel Polling ve WebSockets yöntemlerine alternatif olarak SSE'nin nasıl çalıştığını göstermek amacıyla geliştirilmiştir.

## 🛠️ Kullanılan Teknolojiler

* **Backend:** Python, FastAPI, Uvicorn (Asenkron veri üretimi)
* **Frontend:** HTML5, CSS3, Vanilla JavaScript (EventSource API)
* **Sunum:** Reveal.js

## 📂 Proje Yapısı

* `main.py` : Her saniye rastgele bir hisse fiyatı üreten ve bunu `text/event-stream` formatında yayınlayan FastAPI sunucusu.
* `index.html` : Tarayıcının yerleşik `EventSource` API'sini kullanarak backend'den gelen canlı veriyi sayfayı yenilemeden ekrana basan istemci arayüzü.
* `sunum.html` : Reveal.js kullanılarak hazırlanan kurumsal ve teknik SSE sunum dosyası.

## 🚀 Nasıl Çalıştırılır?

Bu projeyi kendi bilgisayarınızda (localhost) test etmek için aşağıdaki adımları izleyebilirsiniz.

### 1. Gereksinimleri Yükleyin
Python bilgisayarınızda kurulu olmalıdır. Terminali açın ve gerekli backend kütüphanelerini indirin:

`pip install fastapi uvicorn`

### 2. Sunucuyu Başlatın
Terminalden projenin bulunduğu dizine gidin ve FastAPI sunucusunu ayağa kaldırın:

`uvicorn main:app --reload`

*(Sunucu http://127.0.0.1:8000 adresinde çalışmaya başlayacaktır.)*

### 3. İstemciyi Çalıştırın
Herhangi bir ekstra sunucuya ihtiyaç duymadan, sadece projedeki `index.html` dosyasına çift tıklayarak tarayıcıda açın. Ekranda verilerin saniye saniye güncellendiğini göreceksiniz. DevTools (F12) Network sekmesinden `stream` isteğini inceleyerek tek yönlü açık tüneli test edebilirsiniz.

---
**Hazırlayan:** Enes Ülkü
