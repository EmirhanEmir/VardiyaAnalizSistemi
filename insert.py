import psycopg2
from config import load_config

def shift_ekle(shift_adi, baslangic_saat, bitis_saat):
    sql = """INSERT INTO shifts(shift_adi, baslangic_saat, bitis_saat)
            VALUES(%s, %s, %s)"""
    config = load_config()

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                
                cur.execute(sql, (shift_adi, baslangic_saat, bitis_saat))
                conn.commit()
                print("Kayıt başarılı")

    except (Exception, psycopg2.DatabaseError) as error:
        if conn:
            conn.rollback() # herhangi bir hatada hareketi bir önceki güvenli duruma getirir
        print(error)
    finally:
        if conn:
            conn.close()

def employee_ekle(departman, pozisyon, ise_giris_tarihi, aktif):
    # SQL sorgusu yazılır VALUES(%S) güvenli gönderme içindir

    sql = """INSERT INTO employees(departman, pozisyon, ise_giris_tarihi, aktif) 
            VALUES (%s, %s, %s, %s) RETURNING *"""
    
    config = load_config()

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                # komut çalıştır
                cur.execute(sql, (departman, pozisyon, ise_giris_tarihi, aktif)) # execute veriyi tuple içinde ister
                
                conn.commit()
                print("Kayıt başarılı")
    except (Exception, psycopg2.DatabaseError) as error:
        if conn:
            conn.rollback()
        print(error)
    finally:
        if conn:
            conn.close()
    

def employee_shifts_ekle(employee_ad, employee_departman, shift_adi, calisma_tarihi):

    sql = """INSERT INTO employee_shifts(employee_id, shift_id, tarih)
            VALUES(%s, %s, %s)"""

    config = load_config()

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:

                cur.execute("""SELECT employee_id FROM employees WHERE ad = %s AND departman = %s""", (employee_ad, employee_departman)) # ilişki kurulacak verilerin id'leri SELECT ile alınır
                employee_row = cur.fetchone()

                if employee_row:
                    employee_id = employee_row[0] 
                else:
                    raise Exception("Employee bulunamadi")
                
                cur.execute("""SELECT shift_id FROM shifts WHERE shift_adi = %s""", (shift_adi,))
                shift_row = cur.fetchone()

                if shift_row:
                    shift_id = shift_row[0]
                else:
                    raise Exception("Shift bulunamadi")
                
                cur.execute(sql, (employee_id, shift_id, calisma_tarihi))
                conn.commit()
                print("Kayıt başarılı")

    except (Exception, psycopg2.DatabaseError) as error:
        if conn:
            conn.rollback()
        print(error)
    finally:
        if conn:
            conn.close()

def attendance_ekle(employee_ad, employee_departman, tarih, giris_saat, cikis_saat):
    sql = """INSERT INTO attendance(employee_id, tarih, giris_saat, cikis_saat)
            VALUES(%s, %s, %s, %s)"""
    
    config = load_config()

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:

                cur.execute("""SELECT employee_id FROM employees WHERE ad = %s AND departman = %s""", (employee_ad, employee_departman))    
                employee_row = cur.fetchone()

                if employee_row:
                    employee_id = employee_row[0]
                else:
                    raise Exception("Employee bulunamadı")
            
                cur.execute(sql, (employee_id, tarih, giris_saat, cikis_saat))
                conn.commit()
                print("Kayıt başarılı")
            
    except (Exception, psycopg2.DatabaseError) as error:
        if conn:
            conn.rollback()
        print(error)
    finally:
        if conn:
            conn.close()

def performance_score_ekle(employee_id, ay, yil, puan):
    sql = """INSERT INTO performance_scores(employee_id, ay, yil, puan)
            VALUES(%s, %s, %s, %s)"""
    
    config = load_config()

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                
                cur.execute(sql, (employee_id, ay, yil, puan))
                conn.commit()
                print("Kayıt başarılı")
            
    except (Exception, psycopg2.DatabaseError) as error:
        if conn:
            conn.rollback()
        print(error)
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    print("Kayıt işlemleri")       