# Komutlar ve kısayollar

Rehberde geçen komutların tek sayfalık kopya kâğıdı. Hepsini ezberlemen gerekmez; ilk hafta en çok `Esc`, `/clear`, `/rewind` ve `git status` işine yarar.

Tam ve güncel listeler: [Komutlar](https://code.claude.com/docs/en/commands), [Kısayollar](https://code.claude.com/docs/en/interactive-mode), [Terminal komutları](https://code.claude.com/docs/en/cli-reference).

## Terminalde, Claude Code'u açarken

| Komut | Ne yapar |
|---|---|
| `claude` | Bulunduğun klasörde yeni bir oturum açar |
| `claude -c` | Bu klasördeki son konuşmaya devam eder |
| `claude --resume` | Eski oturumların listesini açar, seçtiğine devam eder |
| `claude --version` | Kurulu sürümü gösterir |
| `claude doctor` | Kurulumu kontrol eder, oturum açmaz |
| `claude update` | Son sürüme günceller |

Ayrıntı: [2. bölüm](02-kurulum.md) ve [9. bölüm](09-oturum-devamliligi.md)

## Oturum içinde: komutlar

Komutlar `/` ile başlar. Yalnızca `/` yazarsan liste açılır.

| Komut | Ne yapar | Ne zaman |
|---|---|---|
| `/help` | Yardımı ve komutları gösterir | Takıldığında |
| `/clear` | Boş bir konuşma başlatır | Yeni, ilgisiz bir işe geçerken |
| `/compact` | Konuşmayı özetleyip yer açar | Konuşma çok uzadığında |
| `/rewind` | Konuşmayı veya kodu önceki bir noktaya döndürür | Claude az önce yanlış bir şey yaptığında |
| `/diff` | Yapılan değişiklikleri gösterir | Onaylamadan veya commit'ten önce |
| `/plan` | Plan moduna geçer | Büyük bir işe başlamadan önce |
| `/usage` | Kullanımını ve plan sınırlarını gösterir | Hakkın ne kadar kaldı diye bakarken |
| `/context all` | Konuşmada neyin yer kapladığını gösterir | CLAUDE.md okunuyor mu diye bakarken |
| `/memory` | CLAUDE.md dosyalarını düzenlemeni sağlar | Kural eklerken |
| `/init` | Proje için bir CLAUDE.md hazırlar | Yeni projede |
| `/permissions` | İzin kurallarını yönetir | Bir komutu hep izinli veya yasak yapmak için |
| `/resume` | Eski bir konuşmaya döner | Kaldığın yerden devam ederken |
| `/model` | Yapay zekâ modelini değiştirir | Gerekirse |
| `/security-review` | Branch'teki değişiklikleri güvenlik açısından inceler | Yayınlamadan önce |
| `/doctor` | Kurulum ve ayar sorunlarını arar | Bir şey tuhaf davranıyorsa |
| `/login`, `/logout` | Hesaba giriş ve çıkış | Hesap değiştirirken |
| `/exit` | Claude Code'dan çıkar | İş bitince |

Ayrıntı: [7. bölüm](07-onaylar-ve-riskli-komutlar.md), [8. bölüm](08-claude-md.md), [10. bölüm](10-bir-sey-bozulunca.md)

## Oturum içinde: tuşlar

| Tuş | Ne yapar |
|---|---|
| `Esc` | Çalışan Claude'u durdurur. O ana kadar yapılan iş kalır. |
| `Esc` iki kez | İstek satırı boşsa geri alma menüsünü açar. Satırda yazı varsa yazıyı siler. |
| `Shift + Tab` | İzin modunu değiştirir. Windows'ta çalışmazsa `Alt + M`. |
| `Ctrl + C` | Çalışan işlemi keser. Bir şey çalışmıyorken iki kez basarsan Claude Code kapanır. |
| `Ctrl + D` iki kez | Claude Code'dan çıkar |
| `\` sonra `Enter` | İsteği göndermeden alt satıra geçer. Her terminalde çalışır. |
| Yukarı ok | Önceki isteklerini geri getirir |
| `Tab` | Çıkan öneriyi kabul eder |

## İsteğin başına yazılan işaretler

| İşaret | Ne yapar |
|---|---|
| `/` | Komut listesini açar |
| `@` | Dosya adı seçmeni sağlar. Claude o dosyaya bakar. |
| `!` | Arkasına yazdığın komutu doğrudan terminalde çalıştırır ve çıktısını konuşmaya ekler |

## Git: en çok kullanacakların

Bu komutlar Claude Code'un değil, Git'in komutlarıdır. Terminale yazılır. Claude'dan senin yerine çalıştırmasını da isteyebilirsin.

| Komut | Ne yapar |
|---|---|
| `git status` | Neyin değiştiğini gösterir. En sık kullanacağın komut. |
| `git diff` | Değişikliklerin içeriğini gösterir |
| `git add .` | Tüm değişiklikleri commit'e hazırlar |
| `git commit -m "mesaj"` | Kaydı oluşturur |
| `git log --oneline` | Geçmiş commit'leri kısa liste olarak gösterir |
| `git switch -c feature/ad` | Yeni bir branch açıp ona geçer |
| `git switch main` | `main` branch'ine döner |
| `git restore dosya` | Dosyadaki kaydedilmemiş değişiklikleri geri alır. **Geri dönüşü yoktur.** |

Ayrıntı: [5. bölüm](05-git-ve-github.md) ve [10. bölüm](10-bir-sey-bozulunca.md). Tanımadığın bir komutu çalıştırmadan önce [7. bölümdeki riskli komutlar listesine](07-onaylar-ve-riskli-komutlar.md) bak.

---

[← Önceki: Masaüstü uygulamasıyla başlamak](masaustu-uygulamasi.md) · [İçindekiler](../README.md) · [Sonraki: Hazır istek örnekleri →](istek-ornekleri.md)

**Made By FALCREB**
