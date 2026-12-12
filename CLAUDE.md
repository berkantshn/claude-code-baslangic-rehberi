# Bu repoda çalışırken

Bu dosya Claude Code içindir; sitede yayınlanmaz (`_config.yml` içinde `exclude` listesinde).

## Sayfa tarihleri (her commit öncesi)

`README.md` veya `rehber/` altındaki bir `.md` dosyası değiştiyse, commit'ten önce şunu çalıştır:

```
python araclar/tarihleri-guncelle.py
```

Script, sayfaların ilk yayın ve son değişiklik tarihlerini git geçmişinden okuyup `_config.yml`'e yazar. Bu tarihler sayfa altındaki "Son güncelleme" yazısında, arama motorlarına giden yapılandırılmış veride ve site haritasında kullanılır. `_config.yml`'deki değişikliği aynı commit'e ekle. `/yukle` çalışırken de bu adım uygulanır. Kullanıcıdan bu komutu hatırlaması beklenmez.

`date` ve `last_modified_at` satırlarını elle yazma. Tarihler tırnak içinde olmalı; tırnaksız yazılırsa site derlemesi hata verir. Script bunu zaten doğru yapar.

## Bilinen tuzaklar

- Sayfa kodu tek satıra sıkıştırılır: `_includes/` içindeki satır içi script'lere `//` ile başlayan açıklama yazma, arkasındaki kodu da yoruma çevirir. Açıklamaları Liquid `comment` bloğunda tut.
- Yeni bir rehber sayfası eklenirse `_config.yml` içindeki `defaults` bölümüne de kayıt ekle (başlık, açıklama, menü sırası), sonra tarih script'ini çalıştır. Ana sayfadaki liste, `llms.txt` ve SSS'nin soru-cevap verisi kendiliğinden güncellenir.
- Repo köküne eklenen her `.md` dosyası sitede sayfa olarak yayınlanır. Yayınlanmaması gereken dosyayı `_config.yml`'deki `exclude` listesine ekle.
- Site GitHub Pages'in klasik derlemesiyle üretilir (Jekyll 3.10, `github-pages` paketleri); yalnızca GitHub'ın izin verdiği eklentiler kullanılabilir. Büyük bir değişiklikten önce site Docker'da derlenip denenebilir (`ruby:3.3` imajı, geçici bir kopyada `github-pages` paketiyle).
