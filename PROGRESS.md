# PROGRESS

### [2026-12-16 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - Arama motorları ve yapay zekâ araçları için iyileştirmeler yapıldı (PR #13): paylaşım görseli, sayfa altında yazar ve son güncelleme tarihi, sık sorulan sorulara soru-cevap işaretlemesi, `llms.txt`. Tarihler `araclar/tarihleri-guncelle.py` ile git geçmişinden üretiliyor.
  - Bakım notları `CLAUDE.md` dosyasına yazıldı (PR #14).
  - Sitenin üst menüsüne "⭐ GitHub'da yıldız ver" bağlantısı, her sayfanın altına yıldız daveti eklendi (PR #15).
  - Koyu modda sayfa altı yazılarının okunmama sorunu giderildi: yeni `.sayfa-alti` sınıfı iki temada da yeterli kontrast veriyor (PR #16).
  - Karar: Rehber kişisel sosyal medya hesaplarından ve forumlardan paylaşılmayacak; tanıtım kaynak listeleri ve Google üzerinden yürüyecek. Rehber `alztrk/awesome-turkish-dev` (PR #4) ve `ahmetpulat-turkai/turkce-yapay-zeka-kaynaklari` (issue #1) listelerine önerildi; `free-programming-books` #13763 hâlâ açık.
- **Son Commit:** 386c2ac Merge pull request #16 from berkantshn/fix/koyu-mod-sayfa-alti-kontrast
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** 2027 Ocak başında Search Console'a ve repo trafiğine bakıp yıldız bağlantılarının ve liste başvurularının etkisini ölç.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - Mobilde (dar ekranda) üst menüdeki yıldız bağlantısı ancak menü açılınca görünüyor; bu temanın davranışı. Sayfa altındaki bağlantı her zaman görünür.
  - Üstteki yıldız bağlantısı yeni sekmede, alttaki aynı sekmede açılıyor; küçük bir tutarsızlık.
  - Rehber sayfalarından biri değişince commit'ten önce `araclar/tarihleri-guncelle.py` çalıştırılmalı.
  - Bakım kuralları artık `CLAUDE.md` içinde; aşağıdaki 2026-12-08 notları da hâlâ geçerli.

### [2026-12-08 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - Rehber GitHub Pages sitesi olarak yayınlandı (Jekyll, Just the Docs teması, sürüm sabit) ve `v1.0.0` etiketi atıldı.
  - Tüm bölümler resmî dokümanlarla yeniden karşılaştırıldı; geri alma, `git restore`, `/context all` ve bypass modu anlatımları düzeltildi.
  - Eklenenler: sık sorulan sorular, masaüstü uygulamasıyla başlamak, komutlar ve kısayollar, hazır istek örnekleri, dört şema.
  - Site yeniden tasarlandı: koyu ve açık mod, yol haritalı ana sayfa, Barlow yazı tipi, kapak görselleriyle aynı renkler.
  - Site Google Search Console'da doğrulandı, site haritası gönderildi. Rehber `free-programming-books` listesine önerildi (PR #13763).
- **Son Commit:** e05f85a Merge pull request #10 from berkantshn/fix/yapay-zeka-notu
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** Search Console'da hangi aramaların ziyaretçi getirdiğine bak.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - Yeni sayfa eklenirse `_config.yml` içine başlık, açıklama ve menü sırası da eklenmeli; ana sayfadaki liste oradan üretilir.
  - Sayfa kodu tek satıra sıkıştırılır: `_includes` içindeki script'lere `//` ile başlayan açıklama yazma (koyu mod hatasının sebebi buydu).
  - Ana sayfa `_layouts/ana.html` ile üretilir ve README'nin "Beş temel kural" başlığından sonrasını alır; o başlığın adı değişirse düzen de güncellenmeli.
  - Ürün bilgileri 8 Aralık 2026'da doğrulandı; Claude Code hızlı değiştiği için birkaç ayda bir yeniden karşılaştırılmalı.
  - Siteyi yerelde denemek için GitHub'ın derleyici imajı kullanıldı (`ghcr.io/actions/jekyll-build-pages`, Docker gerekir).
  - Şemaları üreten script notlar reposunda duruyor: `GithubProfileAch/rehber-semalari/semalar.py`.
