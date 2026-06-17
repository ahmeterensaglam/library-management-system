# main.py
import sqlite3
from database import get_connection, init_db

# --- KİTAP İŞLEMLERİ ---

def add_book(title, author):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Books (title, author) VALUES (?, ?)", (title, author))
        conn.commit()
    print(f"'{title}' başarıyla eklendi.")

def list_books():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Books")
        books = cursor.fetchall()
        print("\n--- Kitap Listesi ---")
        for book in books:
            print(f"ID: {book[0]} | Ad: {book[1]} | Yazar: {book[2]} | Durum: {book[3]}")
        print("---------------------\n")

def update_book(book_id, new_title, new_author):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE Books SET title = ?, author = ? WHERE book_id = ?", (new_title, new_author, book_id))
        if cursor.rowcount > 0:
            print("Kitap bilgileri başarıyla güncellendi.")
        else:
            print("Hata: Belirtilen ID'ye sahip kitap bulunamadı.")
        conn.commit()

def delete_book(book_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT status FROM Books WHERE book_id = ?", (book_id,))
        result = cursor.fetchone()

        if result:
            if result[0] == "Borrowed":
                print("Hata: Bu kitap şu an bir üyede, önce iade alınmalı!")
            else:
                cursor.execute("DELETE FROM Books WHERE book_id = ?", (book_id,))
                print("Kitap sistemden tamamen silindi.")
        else:
            print("Hata: Kitap bulunamadı.")
        conn.commit()


# --- ÜYE İŞLEMLERİ ---

def add_member(name, email):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Members (name, email) VALUES (?, ?)", (name, email))
            conn.commit()
        print(f"Üye '{name}' başarıyla kaydedildi.")
    except sqlite3.IntegrityError:
        print("Hata: Bu e-posta adresi sistemde zaten kayıtlı!")

def list_members():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Members")
        members = cursor.fetchall()
        print("\n--- Üye Listesi ---")
        for member in members:
            print(f"ID: {member[0]} | Ad: {member[1]} | E-posta: {member[2]}")
        print("-------------------\n")

def update_member(member_id, new_name, new_email):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE Members SET name = ?, email = ? WHERE member_id = ?", (new_name, new_email, member_id))
            if cursor.rowcount > 0:
                print("Üye bilgileri başarıyla güncellendi.")
            else:
                print("Hata: Belirtilen ID'ye sahip üye bulunamadı.")
            conn.commit()
    except sqlite3.IntegrityError:
        print("Hata: Girdiğiniz yeni e-posta adresi başka bir üyeye ait!")

def delete_member(member_id):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM BorrowRecords WHERE member_id = ? AND return_date IS NULL",
            (member_id,)
        )
        active_records = cursor.fetchone()[0]

        if active_records > 0:
            print("Hata: Bu üyenin iade etmediği kitap var, önce iade alınmalı!")
            return

        cursor.execute("DELETE FROM Members WHERE member_id = ?", (member_id,))
        if cursor.rowcount > 0:
            print("Üye kaydı başarıyla silindi.")
        else:
            print("Hata: Üye bulunamadı.")
        conn.commit()


# --- ÖDÜNÇ ALMA VE İADE İŞLEMLERİ ---

def borrow_book(book_id, member_id):
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT member_id FROM Members WHERE member_id = ?", (member_id,))
        if cursor.fetchone() is None:
            print("Hata: Üye sistemde bulunamadı.")
            return

        cursor.execute("SELECT status FROM Books WHERE book_id = ?", (book_id,))
        result = cursor.fetchone()

        if result and result[0] == "Available":
            cursor.execute("UPDATE Books SET status = 'Borrowed' WHERE book_id = ?", (book_id,))
            cursor.execute("INSERT INTO BorrowRecords (book_id, member_id) VALUES (?, ?)", (book_id, member_id))
            conn.commit()
            print("Kitap başarıyla ödünç verildi.")
        else:
            print("Hata: Kitap sistemde yok veya şu an başkasında.")

def return_book(book_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE Books SET status = 'Available' WHERE book_id = ?", (book_id,))
        cursor.execute("UPDATE BorrowRecords SET return_date = CURRENT_DATE WHERE book_id = ? AND return_date IS NULL", (book_id,))
        if cursor.rowcount > 0:
            print("Kitap başarıyla iade alındı.")
        else:
            print("Hata: İade alınacak aktif bir kayıt bulunamadı.")
        conn.commit()

def list_borrow_records():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """
            SELECT r.record_id, b.title, m.name, r.borrow_date, r.return_date
            FROM BorrowRecords r
            JOIN Books b ON r.book_id = b.book_id
            JOIN Members m ON r.member_id = m.member_id
            ORDER BY r.record_id DESC
        """
        cursor.execute(query)
        records = cursor.fetchall()

        print("\n--- Ödünç İşlem Geçmişi ---")
        for rec in records:
            durum = f"İade Edildi ({rec[4]})" if rec[4] else "Hala Üyede"
            print(f"Kayıt: {rec[0]} | Kitap: {rec[1]} | Üye: {rec[2]} | Veriliş: {rec[3]} | Durum: {durum}")
        print("---------------------------\n")


# --- ANA MENÜ ---

def main():
    init_db()

    while True:
        print("\n=== KÜTÜPHANE YÖNETİM SİSTEMİ ===")
        print("1. Kitap İşlemleri (Ekle/Listele/Güncelle/Sil)")
        print("2. Üye İşlemleri (Ekle/Listele/Güncelle/Sil)")
        print("3. Ödünç Verme / İade Alma")
        print("4. Ödünç Geçmişini Görüntüle")
        print("5. Çıkış")

        main_choice = input("Ana Menü Seçiminiz: ")

        if main_choice == "1":
            print("\n-- KİTAP İŞLEMLERİ --")
            print("1. Kitap Ekle | 2. Listele | 3. Güncelle | 4. Sil")
            sub_choice = input("Seçim: ")

            if sub_choice == "1":
                add_book(input("Kitap Adı: "), input("Yazar: "))
            elif sub_choice == "2":
                list_books()
            elif sub_choice == "3":
                update_book(input("Güncellenecek Kitap ID: "), input("Yeni Ad: "), input("Yeni Yazar: "))
            elif sub_choice == "4":
                delete_book(input("Silinecek Kitap ID: "))
            else:
                print("Geçersiz seçim.")

        elif main_choice == "2":
            print("\n-- ÜYE İŞLEMLERİ --")
            print("1. Üye Ekle | 2. Listele | 3. Güncelle | 4. Sil")
            sub_choice = input("Seçim: ")

            if sub_choice == "1":
                add_member(input("Üye Adı: "), input("E-posta: "))
            elif sub_choice == "2":
                list_members()
            elif sub_choice == "3":
                update_member(input("Güncellenecek Üye ID: "), input("Yeni Ad: "), input("Yeni E-posta: "))
            elif sub_choice == "4":
                delete_member(input("Silinecek Üye ID: "))
            else:
                print("Geçersiz seçim.")

        elif main_choice == "3":
            print("\n-- ÖDÜNÇ İŞLEMLERİ --")
            print("1. Kitap Ödünç Ver | 2. Kitap İade Al")
            sub_choice = input("Seçim: ")

            if sub_choice == "1":
                borrow_book(input("Kitap ID: "), input("Üye ID: "))
            elif sub_choice == "2":
                return_book(input("İade Edilecek Kitap ID: "))
            else:
                print("Geçersiz seçim.")

        elif main_choice == "4":
            list_borrow_records()

        elif main_choice == "5":
            print("Sistemden çıkılıyor... İyi çalışmalar!")
            break

        else:
            print("Geçersiz seçim, lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()