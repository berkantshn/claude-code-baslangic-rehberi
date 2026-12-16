# Değişiklik geçmişi

## [Unreleased]

- Koyu modda sayfa altındaki yazılar zor okunuyordu; rengi iki temada da okunur hâle getirildi.
- Sitenin üst menüsüne ve her sayfanın altına GitHub'da yıldız verme bağlantısı eklendi.
- Link paylaşılınca görünen kapak görseli eklendi; sayfaların altına yazar ve son güncelleme tarihi yazıldı. Tarihler `araclar/tarihleri-guncelle.py` ile git geçmişinden alınır: bir sayfa değişince commit'ten önce bu script çalıştırılır.
- Arama motorları ve yapay zekâ araçları için yapılandırılmış veri zenginleştirildi (rehber sayfaları "teknik makale", sık sorulan sorular "soru-cevap" olarak işaretlendi) ve sitenin özeti `llms.txt` olarak eklendi.

## [1.1.0] - 2026-12-08

- Oturum notları dosyası (PROGRESS.md) eklendi; siteye dahil değildir.
- Ana sayfaya, rehberin yapay zekâ yardımıyla yazıldığı notu geri eklendi (yeni tasarımda düşmüştü).
- Dört şema eklendi: Git akışı, izin modları, secret'ın yeri ve bir şey bozulunca izlenecek adımlar.
- Koyu mod artık sayfalar arasında korunuyor. Sayfa altındaki tema yazısı kaldırıldı; tema ve yazı tipi bilgisi README'ye taşındı.
- Site yeniden tasarlandı: koyu ve açık mod, yol haritalı ana sayfa, yeni yazı tipi ve kapak görselleriyle aynı renkler.
- Üç ek sayfa eklendi: masaüstü uygulamasıyla başlamak, komutlar ve kısayollar, hazır istek örnekleri.
- Safe Vibe Coding Kit anlatımı kit'in güncel sürümüne göre yenilendi; sık sorulan sorulara ve güvenlik bölümüne eklendi.

## [1.0.0] - 2026-12-08

- Rehber web sitesi olarak yayınlandı: menü, arama ve her bölüm için ayrı sayfa. Adres: https://berkantshn.github.io/claude-code-baslangic-rehberi/
- Tüm bölümler resmî dokümanlarla yeniden karşılaştırıldı. Geri alma (`/rewind`), `git restore`, `/context all` ve bypass modu anlatımları düzeltildi.
- Sık sorulan sorular sayfası eklendi.
- İlk yayın (2 Kasım 2026): 12 bölümlük rehber.
