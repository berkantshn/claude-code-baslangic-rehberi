# Sık sorulan sorular

Kısa cevaplar burada, ayrıntılar ilgili bölümde. Ürün bilgileri 8 Aralık 2026'da resmî dokümanla karşılaştırıldı. Fark görürsen resmî doküman esastır.

## Claude Code ücretsiz mi?

Hayır. Resmî dokümana göre ücretsiz claude.ai planı Claude Code içermez. Ücretli bir abonelik veya ön ödemeli Claude Console hesabı gerekir. Güncel fiyatlar için [claude.com/pricing](https://claude.com/pricing) sayfasına bak.

Ayrıntı: [1. bölüm, "Ücretli mi?"](01-claude-code-nedir.md#ücretli-mi)

## Kod bilmeden kullanabilir miyim?

Evet, başlamak için yazılımcı olman gerekmez. Ama ne istediğini net anlatmayı, çalışmanı Git ile kaydetmeyi, onay ekranlarını okumayı ve şifre gibi bilgileri korumayı öğrenmen gerekir. Bu rehber bunları anlatır.

Ayrıntı: [1. bölüm, "Yazılımcı olmak gerekir mi?"](01-claude-code-nedir.md#yazılımcı-olmak-gerekir-mi)

## Türkçe yazabilir miyim?

Evet, isteklerini Türkçe yazabilirsin.

Claude'un her zaman Türkçe cevap vermesini istersen bunun için resmî bir ayar var. `~/.claude/settings.json` dosyasına şunu ekle:

```json
{
  "language": "turkish"
}
```

Dosyada başka ayarlar varsa yalnızca `"language": "turkish"` satırını ekle, gerisine dokunma. Emin değilsen Claude'a "ayarlarıma Türkçe cevap verme ayarını ekle" diyebilirsin. Kaynak: [Settings reference](https://code.claude.com/docs/en/settings-reference#language).

Komut adları (`/help`, `/rewind` gibi) ve onay ekranlarındaki seçenekler İngilizce kalır. Bu rehber onları Türkçe açıklar.

## Terminal kullanmak zorunda mıyım?

Hayır. Claude masaüstü uygulamasındaki **Code** sekmesini kullanabilirsin. Resmî dokümana göre masaüstü uygulaması Claude Code'u içerir, ayrıca bir şey kurman gerekmez. Bunun dışında VS Code içinde veya tarayıcıda [claude.ai/code](https://claude.ai/code) üzerinden de çalışır.

Ayrıntı: [2. bölüm, "Terminal istemiyorsan"](02-kurulum.md#terminal-istemiyorsan)

## Windows'ta çalışır mı? WSL gerekir mi?

Çalışır ve WSL gerekmez. Claude Code doğrudan Windows'ta çalışır. **WSL**, Windows içinde Linux çalıştırma özelliğidir. İstersen onun içinde de kullanabilirsin, ama yeni başlayan için gerekli değildir.

Windows'ta [Git for Windows](https://git-scm.com/downloads/win) kurman önerilir.

Ayrıntı: [2. bölüm](02-kurulum.md)

## Telefondan kullanabilir miyim?

Kısmen. Resmî dokümana göre Claude mobil uygulamasından (iOS ve Android) bulutta çalışan bir oturum başlatıp takip edebilirsin. Bilgisayarında açık olan bir oturumu da telefondan yönetebilirsin.

Telefon, bilgisayar başında değilken işi takip etmek içindir. Öğrenirken bilgisayarda çalışmanı öneririz: dosyaları görmek ve sonucu denemek orada çok daha kolaydır.

Kaynak: [Platformlar](https://code.claude.com/docs/en/platforms)

## İnternet olmadan çalışır mı?

Hayır. Claude Code'un çalışması için internet bağlantısı gerekir.

## Türkiye'den kullanılabilir mi?

Evet. 8 Aralık 2026 itibarıyla Türkiye [desteklenen ülkeler](https://www.anthropic.com/supported-countries) listesindedir. Liste değişebilir, emin olmak için sayfaya bak.

## Dosyalarım ve kodum nereye gidiyor?

Claude Code, işi yapmak için okuduğu içerikleri modele gönderir. Bu yüzden müşteri listesi, kişisel veri veya şifre içeren dosyaları kullanmadan önce düşün. Verilerinin model eğitiminde kullanılıp kullanılmayacağı hesap türüne ve ayarına bağlıdır.

Ayrıntı: [1. bölüm, "Verilerin ne oluyor?"](01-claude-code-nedir.md#verilerin-ne-oluyor) ve [6. bölüm](06-guvenlik.md)

## "You've hit your session limit" yazdı, ne yapmalıyım?

Abonelik planındaki kullanım hakkın o dönem için dolmuş demektir. Bir şey bozulmadı. Mesaj, hakkın ne zaman yenileneceğini gösterir. O saate kadar bekleyip kaldığın yerden devam edebilirsin.

Kullanımını görmek için oturum içinde `/usage` yaz. "Weekly limit" yazıyorsa aynı durumun haftalık olanıdır.

Kaynak: [Maliyet yönetimi](https://code.claude.com/docs/en/costs)

## Claude bir şeyi bozarsa geri alabilir miyim?

Çoğu zaman evet. İki yolun var: Claude Code'un kendi geri alma komutu `/rewind` ve Git. Ama `/rewind` her şeyi geri getirmez, bu yüzden asıl güvencen sık sık commit atmaktır.

Ayrıntı: [10. bölüm](10-bir-sey-bozulunca.md) ve [5. bölüm](05-git-ve-github.md)

## Güvenlik kurallarını tek tek kendim mi yazacağım?

Hayır. Bu rehberin yazarının hazırladığı [Safe Vibe Coding Kit](https://github.com/berkantshn/safe-vibe-coding-kit) hazır bir kural seti, `/yukle` ve `/devam` komutları ve commit öncesi secret taraması verir. Ücretsiz ve açık kaynaktır. Bu rehber kuralların nedenini anlatır, kit ise hazır halini kurar.

Kurmadan önce ne yaptığını oku: [8. bölüm, "Hazır kural seti"](08-claude-md.md#hazır-kural-seti-safe-vibe-coding-kit)

## Güncellemeyi ben mi yapacağım?

Normal kurulum arka planda kendini günceller, bir şey yapman gerekmez. Homebrew veya WinGet ile kurduysan zaman zaman elle güncellemen gerekir.

Ayrıntı: [2. bölüm, "Kurulum komutu"](02-kurulum.md#kurulum-komutu)

## Bu rehber resmî mi?

Hayır. Bu, gayriresmî bir topluluk rehberidir. Anthropic ile bağlantılı değildir. Bir bilgi resmî dokümanla çelişiyorsa resmî doküman doğrudur: [Claude Code dokümantasyonu](https://code.claude.com/docs/en/overview).

---

[← Önceki: Terimler sözlüğü](12-terimler-sozlugu.md) · [İçindekiler](../README.md)

**Made By FALCREB**
