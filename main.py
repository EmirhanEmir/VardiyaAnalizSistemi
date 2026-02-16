import psycopg2
from config import load_config

def print_list(title, rows): # arayüz için verileri gösterim fonksiyonu
    print(f"\n\n\n\n\n\n\n\n\n\n\n\n--- {title} ---")

    if not rows:
        print("Kayıt bulunamadı.")
        return

    # Her sütun için maksimum genişliği bul
    col_widths = []
    num_cols = len(rows[0])

    for col in range(num_cols):
        max_len = max(len(str(row[col])) for row in rows)
        col_widths.append(max_len)

    # Satırları hizalı yazdır
    for row in rows:
        formatted = " | ".join(
            str(item).ljust(col_widths[i] + 2)  # +2 ekstra boşluk
            for i, item in enumerate(row)
        )
        print(formatted)



def gec_kalanlar():
    config = load_config()
    res_list = []

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:

                cur.execute("""SELECT e.employee_id, e.ad, a.tarih, a.giris_saat-s.baslangic_saat FROM employee_shifts AS es JOIN attendance AS a 
                               ON es.employee_id = a.employee_id JOIN shifts AS s ON s.shift_id = es.shift_id 
							   JOIN employees AS e ON e.employee_id = es.employee_id 
							   WHERE a.tarih = es.tarih AND a.giris_saat > s.baslangic_saat + INTERVAL '10 minutes' """)
                row = cur.fetchone() # sonuçlar satır satır okunur

                while row is not None:
                    res_list.append((row[0], row[1], row[2], row[3])) # SQL sorgusunda istenen kolonlar sırasına uygun şekilde listeye eklenir
                    row = cur.fetchone()

                print_list("GEÇ KALANLAR", res_list)
                x = input("\n\n\nDEVAM ETMEK İÇİN TUŞLAYINIZ")

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

def devamsizlik():
    config = load_config()
    res_list = []

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:

                cur.execute("""SELECT es.employee_id, e.ad, es.tarih FROM employee_shifts AS es LEFT JOIN attendance AS a
                            ON es.tarih = a.tarih JOIN employees AS e ON e.employee_id = es.employee_id WHERE a.attendance_id IS NULL""")
                row = cur.fetchone()

                while row is not None:
                    res_list.append((row[0], row[1], row[2]))
                    row = cur.fetchone()
                
                print_list("DEVAMSIZLIK RAPORU", res_list)
                x = input("\n\n\nDEVAM ETMEK İÇİN TUŞLAYINIZ")

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

def departman_ortalamalari():
    config = load_config()
    res_list = []

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:

                cur.execute( """SELECT e.departman, AVG(ps.puan) AS departman_ortalaması FROM performance_scores AS ps JOIN employees AS e 
                            ON ps.employee_id = e.employee_id GROUP BY departman ORDER BY AVG(ps.puan) DESC""")
                row = cur.fetchone()

                while row is not None:
                    res_list.append((row[0], row[1]))
                    row = cur.fetchone()

                print_list("EN İYİ PERFORMANSLI DEPARTMAN", res_list)
                x = input("\n\n\nDEVAM ETMEK İÇİN TUŞLAYINIZ")
    
    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

def fazla_mesai_yapanlar():
    config = load_config()
    res_list = []

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute("""SELECT es.employee_id, e.ad ,SUM(a.cikis_saat - s.bitis_saat) AS mesai FROM employee_shifts AS es JOIN attendance AS a 
                            ON es.employee_id = a.employee_id JOIN shifts AS s ON es.shift_id = s.shift_id AND a.tarih = es.tarih 
							JOIN employees AS e ON es.employee_id = e.employee_id
                            GROUP BY es.employee_id, e.ad ORDER BY mesai DESC""")
                row = cur.fetchone()

                while row is not None:
                    res_list.append((row[0], row[1], row[2]))
                    row = cur.fetchone()

                print_list("FAZLA MESAİ RAPORU", res_list)
                x = input("\n\n\nDEVAM ETMEK İÇİN TUŞLAYINIZ")

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

def performansi_düsenler():
    config = load_config()
    res_list = []

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute("""SELECT ps1.employee_id, e.ad, ps1.puan AS geçen_ay, ps2.puan AS bu_ay FROM performance_scores AS ps1
                            JOIN performance_scores AS ps2 ON ps1.employee_id = ps2.employee_id JOIN employees as e
							on e.employee_id = ps1.employee_id
                            WHERE ps1.yil = 2026 AND ps1.ay = ps2.ay-1 AND ps1.puan >ps2.puan""")
                row = cur.fetchone()

                while row is not None:
                    res_list.append((row[0], row[1], row[2], row[3]))
                    row = cur.fetchone()

                print_list("PERFORMANSI DÜŞEN ÇALIŞANLAR", res_list)
                x = input("\n\n\nDEVAM ETMEK İÇİN TUŞLAYINIZ")
            
    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

def hatali_kayitlar():
    config = load_config()

    try: 
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute("""SELECT employee_id, COUNT(*), tarih FROM employee_shifts 
                            GROUP BY employee_id, tarih HAVING COUNT(*) > 1""") 
                row = cur.fetchone()

                while row is not None:
                    print(row)
                    row = cur.fetchone()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)


if __name__ == "__main__":

    while True:
        print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n========================================\n   VARDİYA ANALİZ VE PERFORMANS SİSTEMİ\n========================================\n\n\n")
        print(" 1- Geç kalan çalışanları listele\n 2- Devamsızlık raporu\n 3- En iyi performanslı departman\n 4- Fazla mesai raporu\n 5- Riskli çalışanlar\n 0- Çıkış\n")
        menu_secim = input("İşlem Seçiniz: ")
        print("\n\n")

        if menu_secim=="0":
            break

        elif menu_secim=="1":
            gec_kalanlar()

        elif menu_secim=="2":
            devamsizlik()

        elif menu_secim=="3":
            departman_ortalamalari()

        elif menu_secim=="4":
            fazla_mesai_yapanlar()
        
        elif menu_secim=="5":
            performansi_düsenler()
        
        else:
            x = input("\n\n\nYANLIŞ TUŞLAMA YAPTINIZ DEVAM ETMEK İÇİN TUŞLAYINIZ")