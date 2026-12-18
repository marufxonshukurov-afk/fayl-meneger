import os
from pathlib import Path


class FaylMenejer:
    def init(self):
        self.papka = Path.cwd()

    # Fayl va papkalarni ko'rish
    def korish(self):
        print("\n--- Fayllar ro'yxati ---")
        for fayl in self.papka.iterdir():
            if fayl.is_dir():
                print("[PAPKA]", fayl.name)
            else:
                print("[FAYL]", fayl.name)

    # Yangi papka yaratish
    def papka_yaratish(self):
        nom = input("Papka nomini kiriting: ")
        yangi = self.papka / nom

        if yangi.exists():
            print("Bunday nom mavjud!")
        else:
            yangi.mkdir(parents=True)
            print("Papka muvaffaqiyatli yaratildi!")

    # Fayl nomini o'zgartirish
    def nom_ozgartirish(self):
        eski = input("Eski fayl nomi: ")
        yangi = input("Yangi fayl nomi: ")

        eski_yol = self.papka / eski
        yangi_yol = self.papka / yangi

        if eski_yol.is_file():
            if yangi_yol.exists():
                print("Yangi nom allaqachon mavjud!")
            else:
                eski_yol.rename(yangi_yol)
                print("Fayl nomi o'zgartirildi!")
        else:
            print("Fayl topilmadi!")

    # Faylni o'chirish
    def ochirish(self):
        nom = input("O'chiriladigan fayl nomi: ")
        fayl = self.papka / nom

        if fayl.is_file():
            fayl.unlink()
            print("Fayl muvaffaqiyatli o'chirildi!")
        else:
            print("Fayl topilmadi!")

    # Asosiy menyu
    def menyu(self):
        while True:
            print("\n===== FAYL MENEJERI =====")
            print("1. Fayllarni ko'rish")
            print("2. Papka yaratish")
            print("3. Fayl nomini o'zgartirish")
            print("4. Faylni o'chirish")
            print("5. Chiqish")

            tanlov = input("Tanlovingiz: ")

            try:
                if tanlov == "1":
                    self.korish()
                elif tanlov == "2":
                    self.papka_yaratish()
                elif tanlov == "3":
                    self.nom_ozgartirish()
                elif tanlov == "4":
                    self.ochirish()
                elif tanlov == "5":
                    print("Dastur tugatildi!")
                    break
                else:
                    print("Noto'g'ri tanlov!")

            except PermissionError:
                print("Ruxsat berilmadi!")
            except OSError as xato:
                print("Xatolik:", xato)


# Dasturni ishga tushirish
dastur = FaylMenejer()
dastur.menyu()
