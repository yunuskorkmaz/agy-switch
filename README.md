# agy-switch

`agy` (Antigravity CLI) için hesap değiştirici. Kayıtlı hesaplar arasında geçiş yapar; `run` komutu aktif hesabın kotası bitmişse sıradaki hesaba geçip `agy`'yi çalıştırır.

Kimlik bilgileri macOS Keychain'de kalır (servis adı `agy-switch`). `accounts.json` yalnız e-posta adreslerini tutar.

## Gereksinimler

- macOS (`security` komutu kullanılır)
- Python 3
- `~/.local/bin/agy` konumunda kurulu `agy`

## Kurulum

```sh
git clone https://github.com/yunuskorkmaz/agy-switch.git
cd agy-switch
```

## Kullanım

```sh
python3 agy_switch.py add          # yeni hesapla giriş yap ve kaydet
python3 agy_switch.py save         # açık olan hesabı kaydet
python3 agy_switch.py use          # listeden hesap seç (ya da: use <e-posta>)
python3 agy_switch.py status       # aktif ve kayıtlı hesaplar
python3 agy_switch.py run [args]   # gerekirse hesap değiştir, agy'yi çalıştır
```

## Ekran görüntüsü

<!-- docs/screenshot.png ya da GIF ekleyin: ![Ekran görüntüsü](docs/screenshot.png) -->
_Eklenecek._

## Teknolojiler

Python (yalnız standart kütüphane), macOS Keychain.

## Lisans

Bu repoda lisans dosyası yok.
