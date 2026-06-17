# Kütüphane Yönetim Sistemi (Library Management System)

Bu proje, Ostim Teknik Üniversitesi İş Yeri Uygulaması kapsamında Python ve SQLite kullanılarak geliştirilmiş, CLI (Komut Satırı Arayüzü) tabanlı interaktif bir Kütüphane Yönetim Sistemi uygulamasıdır. 

Temel amacı; ilişkisel veritabanı (RDBMS) mantığını, veri bütünlüğünü (Data Integrity) ve savunmacı programlama (Defensive Programming) yaklaşımlarını gerçek dünya senaryolarıyla (CRUD operasyonları) simüle etmektir.

---

## 🚀 Projenin Kapsamı ve Özellikleri

### 1. Kitap Yönetimi (Book Management)
* **Ekleme & Listeleme:** Sisteme yeni kitaplar eklenebilir ve mevcut kitapların anlık durumu (Müsait/Ödünçte) görüntülenebilir.
* **Güncelleme & Silme:** Kitap bilgileri düzenlenebilir. Ancak sistemde veri bütünlüğünü korumak adına, *şu an bir üyede olan (ödünç verilmiş) kitapların silinmesi programatik olarak engellenmiştir.*

### 2. Üye Yönetimi (Member Management)
* **Kayıt ve Doğrulama:** E-posta adresleri benzersiz (Unique) olarak tanımlanmıştır. Aynı e-posta ile sistemde ikinci bir kayıt açılamaz.
* **Güvenli Silme İşlemi:** Üzerinde iade edilmemiş kitap bulunan üyelerin sistemden silinmesi kısıtlanmıştır (Foreign Key ve mantıksal kontroller ile).

### 3. Ödünç & İade Sistemi (Borrow/Return System)
* Kitaplar üyelere ödünç verilirken hem üyenin sistemde olup olmadığı kontrol edilir, hem de kitabın müsaitlik durumu doğrulanır.
* İade işlemlerinde, kitabın durumu güncellenir ve aktif iade tarihi veritabanına otomatik olarak işlenir.

### 4. Raporlama ve Analiz
* Gelişmiş SQL `JOIN` sorguları kullanılarak; kitaplar, üyeler ve işlem geçmişi birleştirilir. Kimin, hangi kitabı, ne zaman aldığı ve iade edip etmediği detaylı bir geçmiş ekranında sunulur.

---

## 🛠️ Kullanılan Teknolojiler
* **Programlama Dili:** Python 
* **Veritabanı:** SQLite3
* **Veritabanı Yönetimi:** DB-API (`sqlite3` modülü)
* **Versiyon Kontrol Sistemi:** Git & GitHub

---

## 📂 Dosya Yapısı

```text
library-management-system/
│
├── main.py          # CRUD işlemleri ve CLI menü yönetiminin yapıldığı ana uygulama
├── database.py      # SQLite veritabanı bağlantısı ve kurulum betiği
├── schema.sql       # Tabloları ve kısıtlamaları (Foreign Key) tanımlayan SQL şeması
├── tests.txt        # Senaryo bazlı manuel test dökümantasyonu
└── README.md        # Proje açıklamaları