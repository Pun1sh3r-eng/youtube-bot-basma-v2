import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# --- AYARLAR ---
video_url = input("Shorts/Video Linki: ")
izleme_suresi = int(input("Kaç saniye izlensin? (Shorts için 15-30 önerilir): "))

def bot_baslat():
    chrome_options = Options()
    chrome_options.add_argument("--headless") # Arka planda çalıştır (Termux için şart)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--mute-audio") # Sesi kapat (Hata vermemesi için)
    
    # Gerçek kullanıcı gibi görünmek için User-Agent
    user_agent = "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36"
    chrome_options.add_argument(f'user-agent={user_agent}')

    driver = webdriver.Chrome(options=chrome_options)

    try:
        print(f"[*] İzleyici gönderiliyor... {video_url}")
        driver.get(video_url)
        
        # Videonun yüklenmesi ve "Oynat" simülasyonu için bekleme
        time.sleep(5) 
        
        # Rastgele izleme süresi (Doğallık katar)
        bekle = izleme_suresi + random.randint(1, 5)
        print(f"[+] Video şu an oynatılıyor. Süre: {bekle} saniye...")
        time.sleep(bekle)
        
        print("[!] İzleme tamamlandı, oturum kapatılıyor.")
    except Exception as e:
        print(f"[-] Hata oluştu: {e}")
    finally:
        driver.quit()

# Sonsuz döngü (Sen durdurana kadar devam eder)
while True:
    bot_baslat()
    ara_ver = random.randint(5, 15)
    print(f"[*] Bir sonraki izleyici için {ara_ver} saniye mola...")
    time.sleep(ara_ver)
