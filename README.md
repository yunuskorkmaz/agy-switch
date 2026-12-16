# agy-switch

`agy` (Antigravity CLI) için, kota bitince sıradaki kayıtlı hesaba geçen hesap değiştirici.

## Özellikler

- Birden fazla hesabı kaydetme ve aralarında geçiş
- `run`: aktif hesabın kotası bitmişse hesabı değiştirip `agy`'yi çalıştırır
- Kimlik bilgileri macOS Keychain'de kalır; `accounts.json` yalnız e-posta tutar

## Teknolojiler

Python (yalnız standart kütüphane), macOS Keychain.

## Kurulum ve çalıştırma

Gereksinimler: macOS, Python 3, `~/.local/bin/agy` konumunda `agy`.

```sh
git clone https://github.com/yunuskorkmaz/agy-switch.git
cd agy-switch
python3 agy_switch.py add          # yeni hesapla giriş yap ve kaydet
python3 agy_switch.py save         # açık hesabı kaydet
python3 agy_switch.py use          # listeden seç (ya da: use <e-posta>)
python3 agy_switch.py status
python3 agy_switch.py run [args]
```

## Test

Otomatik test yok.

## Ekran görüntüsü

<!-- ![Ekran görüntüsü](docs/screenshot.png) -->
_Eklenecek._

## Durum ve lisans

Kişisel araç. Lisans dosyası yok.
