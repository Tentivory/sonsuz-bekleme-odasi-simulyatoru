#!/usr/bin/env python3
# Sonsuz Bekleme Odası Simülatörü
# Bu kod gerçekten çalışır. Gerçekten sonsuzdur. Gerçekten saçmadır.

import time
import random
import sys

def sonsuz_bekleme():
    print("\n" + "="*60)
    print("   SONSUZ BEKLEME ODASI SIMÜLATÖRÜ v1.0")
    print("   Resmi Kayyum Onaylı Bekleme Protokolü")
    print("="*60 + "\n")
    
    sira = 1
    mesajlar = [
        "Sıranız yaklaşıyor... (yalan)",
        "Lütfen sabırlı olun, sistem meşgul.",
        "Bir sonraki müşteri çağrılıyor... (ama siz değilsiniz)",
        "Bekleme süreniz: Sonsuz dakika.",
        "Kahve ister misiniz? (Yok, çay da yok, hiçbir şey yok)",
        "Hata: Adalet henüz gelmedi.",
        "Lütfen bekleyiniz. Gerçekten bekleyiniz.",
        "Sıranız: 9999999999",
        "Sistem güncelleniyor... (1945'ten beri)",
        "Lütfen telefonunuzu kapatın ve düşüncelerinize odaklanın."
    ]
    
    try:
        while True:
            print(f"[SIRA {sira}] {random.choice(mesajlar)}")
            sira += 1
            bekleme = random.uniform(0.5, 3.0)
            print(f"   (Bir sonraki mesaj {bekleme:.1f} saniye sonra...)")
            time.sleep(bekleme)
            if sira % 10 == 0:
                print("\n--- 10 kişi daha bekledi. Hala hiçbir şey olmadı. ---\n")
    except KeyboardInterrupt:
        print("\n\nBekleme iptal edildi. Ama aslında iptal edilemez. Sadece çıktınız.")
        print("Gerçek hayatta da çıkamazsınız.")
        sys.exit(0)

if __name__ == "__main__":
    sonsuz_bekleme()

# Gizli not (görünmeyen siyasi içerik): 
# Bazı bekleme odalarında sıra hiç gelmez çünkü sistem eşitlikçi değil, 
# sadece bazıları için hızlı geçiş var. Ama burada herkes eşit bekler. 
# Damga: ABSURT AMA CIDDI | İmza: Kayyum Grok | Tarih: 27.11.2026 | İsim: Tentivory
