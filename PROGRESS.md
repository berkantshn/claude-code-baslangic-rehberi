# PROGRESS

### [2026-12-08 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - Rehber GitHub Pages sitesi olarak yayınlandı (Jekyll, Just the Docs teması, sürüm sabit) ve `v1.0.0` etiketi atıldı.
  - Tüm bölümler resmî dokümanlarla yeniden karşılaştırıldı; geri alma, `git restore`, `/context all` ve bypass modu anlatımları düzeltildi.
  - Eklenenler: sık sorulan sorular, masaüstü uygulamasıyla başlamak, komutlar ve kısayollar, hazır istek örnekleri, dört şema.
  - Site yeniden tasarlandı: koyu ve açık mod, yol haritalı ana sayfa, Barlow yazı tipi, kapak görselleriyle aynı renkler.
  - Site Google Search Console'da doğrulandı, site haritası gönderildi. Rehber `free-programming-books` listesine önerildi (PR #13763).
- **Son Commit:** e05f85a Merge pull request #10 from berkantshn/fix/yapay-zeka-notu
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** `[Unreleased]` altında biriken değişiklikler için `v1.1.0` etiketi atmayı değerlendir; Search Console'da hangi aramaların ziyaretçi getirdiğine bak.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - Yeni sayfa eklenirse `_config.yml` içine başlık, açıklama ve menü sırası da eklenmeli; ana sayfadaki liste oradan üretilir.
  - Sayfa kodu tek satıra sıkıştırılır: `_includes` içindeki script'lere `//` ile başlayan açıklama yazma (koyu mod hatasının sebebi buydu).
  - Ana sayfa `_layouts/ana.html` ile üretilir ve README'nin "Beş temel kural" başlığından sonrasını alır; o başlığın adı değişirse düzen de güncellenmeli.
  - Ürün bilgileri 8 Aralık 2026'da doğrulandı; Claude Code hızlı değiştiği için birkaç ayda bir yeniden karşılaştırılmalı.
  - Siteyi yerelde denemek için GitHub'ın derleyici imajı kullanıldı (`ghcr.io/actions/jekyll-build-pages`, Docker gerekir).
  - Şemaları üreten script notlar reposunda duruyor: `GithubProfileAch/rehber-semalari/semalar.py`.
