# Masaüstü uygulamasıyla başlamak

Terminal kullanmak istemiyorsan Claude Code'u Claude masaüstü uygulamasının içinden kullanabilirsin. Düğmeli, pencereli bir arayüzdür ve aynı işi yapar. Bu sayfa ilk oturumu açana kadar olan adımları anlatır.

Uygulama sık güncellenir. Ekranın burada anlatılandan farklıysa resmî sayfa esastır: [Get started with the desktop app](https://code.claude.com/docs/en/desktop-quickstart).

## Gerekenler

- **Ücretli bir abonelik:** Resmî dokümana göre masaüstünde Claude Code için Pro, Max, Ultra, Team veya Enterprise aboneliği gerekir. ([1. bölüm, "Ücretli mi?"](01-claude-code-nedir.md#ücretli-mi))
- **Bilgisayar:** macOS veya Windows. Linux sürümü deneme (beta) aşamasındadır.
- **Git:** Zorunlu değil, ama bu rehberdeki güvenli çalışma düzeni için kur. ([2. bölüm, "Git'i de kur"](02-kurulum.md#giti-de-kur))

Ayrıca Node.js veya terminal sürümünü kurman gerekmez. Masaüstü uygulaması Claude Code'u içinde getirir.

## 1. Kur ve giriş yap

1. Kurulum dosyasını yalnızca [resmî sayfadaki](https://code.claude.com/docs/en/desktop-quickstart) indirme bağlantısından indir.
2. Dosyayı çalıştırıp kurulumu tamamla.
3. Uygulamayı aç (Windows'ta Başlat menüsünden, macOS'ta Uygulamalar klasöründen) ve hesabınla giriş yap.

## 2. Code sekmesini aç

Kenar çubuğunun üstündeki **Code** sekmesine tıkla. Sekmelerde yalnızca simge görünüyorsa fareyle üzerine gelince adı çıkar.

Tıklayınca bir uyarı çıkarsa:

| Gördüğün | Ne yapmalı |
|---|---|
| Planını yükseltmeni isteyen ekran | Ücretli bir plana geçmen gerekir |
| Çevrimiçi giriş yapmanı isteyen ekran | Girişi tamamla ve uygulamayı yeniden başlat |
| 403 hatası | [Resmî sorun giderme sayfasına](https://code.claude.com/docs/en/desktop#403-or-authentication-errors-in-the-code-tab) bak |

## 3. Proje klasörünü seç

Önce bilgisayarında bu proje için boş bir klasör oluştur. Belgeler klasörünün tamamını veya ana kullanıcı klasörünü seçme: Claude seçtiğin klasördeki dosyalar üzerinde çalışır.

İstek kutusunun altındaki satırda:

1. İlk düğme çalışma ortamını seçer. **Local** grubundaki en üst seçeneği seç. Böylece Claude senin bilgisayarında çalışır.
2. Yanındaki klasör düğmesine tıkla, **Open folder…** seç ve proje klasörünü göster.

## 4. İzin modunu seç

Aynı satırda **izin modu** seçicisi vardır. Claude'un sana sormadan ne kadar iş yapacağını belirler:

| Mod | Ne yapar |
|---|---|
| **Manual** | Dosya değiştirmeden ve komut çalıştırmadan önce sorar. Değişikliği gösterir, kabul veya ret düğmesi verir. |
| **Accept edits** | Dosya düzenlemelerini sormadan yapar, diğer komutların çoğunu yine sorar. |
| **Plan** | Dosyalara dokunmadan önce bir plan önerir. |
| **Auto** | Rutin onay sormadan ilerler. Arka planda bir denetleyici riskli işlemleri engellemeye çalışır. Her hesapta görünmeyebilir. |

Yeni başlıyorsan **Manual** ile başla. Modları oturum sırasında değiştirebilirsin. Ayrıntı: [7. bölüm](07-onaylar-ve-riskli-komutlar.md)

## 5. İsteğini yaz

Ne istediğini kutuya yazıp `Enter`'a bas. İlk deneme için [3. bölümdeki](03-ilk-proje.md) tanıtım sitesi isteğini kullanabilirsin. İyi istek yazmak terminalde de masaüstünde de aynıdır: [4. bölüm](04-iyi-istek-yazmak.md)

## 6. Değişiklikleri incele

- **Manual modda** Claude her değişikliği önce gösterir. Neyin değişeceğini okuyup kabul veya ret düğmesine basarsın.
- **Diğer modlarda** Claude değişikliği yapar ve `+12 -1` gibi bir gösterge çıkar (12 satır eklendi, 1 satır silindi). Göstergeye tıklayınca değişiklikleri dosya dosya görürsün.

Değişiklik ekranında bir satırın üzerine gelip **+** işaretine tıklayarak o satıra yorum yazabilirsin. Yorumlarını Windows'ta `Ctrl + Enter`, macOS'ta `Cmd + Enter` ile gönderirsin. Claude yorumları okuyup düzeltir.

## Bilmen gereken birkaç şey

- **Durdurmak:** Claude yanlış yöne gidiyorsa durdurma düğmesine bas. Durdurmadan yön vermek için düzeltmeni yazıp `Enter`'a da basabilirsin.
- **Dosya göstermek:** İstek kutusuna `@` yazıp dosya adını seçersen Claude o dosyaya bakar.
- **Komutlar:** `/` yazınca komut listesi açılır.
- **Terminal gerekirse:** Uygulamanın içinde bir terminal bölmesi vardır. Git komutlarını oraya yazabilirsin.
- **CLAUDE.md:** Kuralların terminal sürümüyle ortaktır. [8. bölümde](08-claude-md.md) anlatılan dosya burada da geçerlidir.

## Rehberin geri kalanı sana nasıl uyar?

Rehberin bölümleri çoğunlukla terminali anlatır, ama anlatılan düzen aynıdır:

- **Aynen geçerli:** [iyi istek yazmak](04-iyi-istek-yazmak.md), [Git ve GitHub](05-git-ve-github.md), [güvenlik](06-guvenlik.md), [CLAUDE.md](08-claude-md.md), [sık yapılan hatalar](11-sik-yapilan-hatalar.md).
- **Farklı olan:** Terminaldeki tuşlar ve bazı komutlar yerine ekrandaki düğmeleri kullanırsın. Örneğin izin modunu `Shift + Tab` yerine mod seçicisinden değiştirirsin.

Masaüstü uygulamasının bütün özellikleri için: [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop).

---

[← Önceki: Terimler sözlüğü](12-terimler-sozlugu.md) · [İçindekiler](../README.md) · [Sonraki: Komutlar ve kısayollar →](komutlar-ve-kisayollar.md)

**Made By FALCREB**
