DOSYA_ADI = "gorevler.txt"

def gorevleri_yukle():
    gorevler = []
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            for satir in dosya:
                gorev = satir.strip()
                if gorev:
                    gorevler.append(gorev)
        print("\n✅ Görevler Başarıyla Yüklendi!")
    except FileNotFoundError:
        print("\nℹ️ Görev dosyası bulunamadı, yeni bir liste oluşturuluyor.")
    except Exception as hata:
        print(f"\n❌ Dosya okunurken bir hata oluştu: {hata}")
    return gorevler

def gorevleri_kaydet(gorevler):
    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            for gorev in gorevler:
                dosya.write(gorev + "\n")
        print("💾 Değişiklikler kaydedildi.")
    except Exception as hata:
        print(f"❌ Dosya kaydedilirken bir hata oluştu: {hata}")

def gorev_listele(gorevler):
    if not gorevler:
        print("\n📭 Henüz görev bulunmamaktadır.")
    else:
        print("\n--- GÖREV LİSTESİ ---")
        for i, gorev in enumerate(gorevler, 1):
            print(f"{i}. {gorev}")
        print("--------------------")

def gorev_ekle(gorevler):
    yeni_gorev = input("Lütfen yeni görev giriniz: ")
    if yeni_gorev.strip():
        gorevler.append(yeni_gorev)
        gorevleri_kaydet(gorevler)
        print("✅ Göreviniz eklendi.")
    else:
        print("⚠️ Görev metni boş olamaz!")

def gorev_duzenle(gorevler):
    gorev_listele(gorevler)
    try:
        secim = int(input("Düzenlemek istediğiniz görevin numarası: "))
        if 1 <= secim <= len(gorevler):
            yeni_metin = input("Lütfen yeni görev metnini yazınız: ")
            if yeni_metin.strip():
                gorevler[secim - 1] = yeni_metin
                gorevleri_kaydet(gorevler)
                print("✅ Görev güncellendi.")
        else:
            print("⚠️ Geçersiz numara!")
    except ValueError:
        print("⚠️ Lütfen geçerli bir sayı giriniz!")

def gorev_sil(gorevler):
    gorev_listele(gorevler)
    if not gorevler: return

    try:
        secim = int(input("Silmek istediğiniz görev numarasını yazınız: "))
        if 1 <= secim <= len(gorevler):
            gorevler.pop(secim - 1)
            gorevleri_kaydet(gorevler) # Parametre eklendi
            print("🗑️ Görev başarıyla silindi!")
        else:
            print("⚠️ Geçersiz numara!")
    except ValueError:
        print("⚠️ Geçersiz bir sayı girildi!")

def main():
    gorevler = gorevleri_yukle()
    while True:
        print("\n--- TO-DO LIST UYGULAMASI ---")
        print("1. Görevleri Listele")
        print("2. Yeni Görev Ekle")
        print("3. Görev Düzenle")
        print("4. Görev Sil")
        print("5. Çıkış")

        try:
            secim = input("İşlem seçiniz (1-5): ")

            if secim == "1":
                gorev_listele(gorevler)
            elif secim == "2":
                gorev_ekle(gorevler)
            elif secim == "3":
                gorev_duzenle(gorevler)
            elif secim == "4":
                # Buradaki parametre hatası düzeltildi
                gorev_sil(gorevler)
            elif secim == "5":
                print("👋 Çıkış yapılıyor...")
                break
            else:
                print("⚠️ Geçersiz Seçim, lütfen 1-5 arası bir rakam girin.")
        except Exception as e:
            print(f"Bir hata oluştu: {e}")

if __name__ == "__main__":
    main()