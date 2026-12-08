# Hazır istek örnekleri

Kopyalayıp kendine göre değiştirebileceğin istekler. Parantez içindeki yerleri kendi bilginle doldur. İyi isteğin mantığını [4. bölüm](04-iyi-istek-yazmak.md) anlatır; burası onun örnek defteridir.

Bunlar sihirli cümleler değildir. İşe yaramalarının nedeni, Claude'a ne istediğini, sınırı ve kontrolü açıkça söylemeleridir.

## Projeye başlarken

```text
(Ne yapmak istediğini bir iki cümleyle yaz.)

Önce bana kısa bir plan çıkar, hiçbir dosyayı değiştirme.
Planda hangi dosyaları oluşturacağını ve hangi araçları kullanacağını yaz.
Gerekmedikçe kütüphane ekleme. Bana sade anlat, kullandığın terimleri kısaca açıkla.
```

Mevcut bir projeyi ilk kez açıyorsan:

```text
Bu projeyi incele ve bana sade dille anlat: ne işe yarıyor, hangi dosya ne yapıyor,
nasıl çalıştırılıyor? Hiçbir şeyi değiştirme.
```

## Yeni bir özellik eklerken

```text
(Sayfa veya dosya adı) içine (özellik) ekle.

Sınırlar:
- Yalnızca bu özellikle ilgili dosyalara dokun.
- Mevcut tasarımı ve çalışan kısımları değiştirme.
- Yeni kütüphane gerekiyorsa önce bana sor.

Bitince neyi değiştirdiğini ve nasıl deneyeceğimi yaz.
```

## Hata düzeltirken

```text
(Ne yaparken) şu hatayı alıyorum:

(Hata mesajının tamamını buraya yapıştır.)

En son (yaptığın son değişiklik) yapmıştım.
Önce hatanın nedenini bana anlat. Düzeltmeyi ben onaylayınca yap.
```

Hata mesajı yoksa, sadece sonuç yanlışsa:

```text
(Sayfa veya özellik) beklediğim gibi çalışmıyor.
Beklediğim: (ne olmalıydı)
Olan: (ne oluyor)
Nedenini bul ve anlat. Tahmin yürütüyorsan bunu açıkça söyle.
```

## Anlamadığın bir şey olduğunda

```text
Az önce yaptığın değişikliği yazılımcı olmayan birine anlatır gibi anlat.
Hangi dosyada ne değişti ve neden?
```

```text
Benden onay istediğin bu komut ne yapıyor? Geri alınabilir mi?
Çalıştırmazsam ne olur?
```

## Kaydederken (Git)

```text
Git durumunu göster. Commit'e girecek dosyaları listele.
Listede .env veya şifre içerebilecek bir dosya varsa dur ve bana söyle.
Sorun yoksa değişiklikleri anlamlı bir mesajla commit et.
```

```text
Bu iş için yeni bir branch aç, değişiklikleri commit et ve pull request oluştur.
Main'e doğrudan bir şey gönderme.
```

Bu terimler sana yabancıysa önce [5. bölümü](05-git-ve-github.md) oku.

## Güvenlik kontrolü

```text
Bu projede şifre, API anahtarı veya token gibi gizli bilgi içeren bir yer var mı, kontrol et.
Bulursan değerini ekrana yazma; yalnızca hangi dosyada olduğunu söyle.
.gitignore dosyasında .env satırının olduğunu da doğrula.
```

```text
Bu projeyi herkese açık (public) yapmadan önce nelere bakmalıyım?
Projeyi incele ve sorun gördüğün yerleri listele. Henüz hiçbir şeyi değiştirme.
```

Ayrıntı: [6. bölüm](06-guvenlik.md)

## Bir şey bozulduğunda

```text
Dur. Son isteğimden beri hangi dosyaları değiştirdin? Listele, başka bir şey yapma.
```

```text
(Özellik) az önce çalışıyordu, şimdi çalışmıyor.
Son değişikliklerden hangisi bozmuş olabilir? Önce nedenini bul.
Bulamazsan son çalışan hale nasıl dönebileceğimi adım adım anlat.
```

Ayrıntı: [10. bölüm](10-bir-sey-bozulunca.md)

## Yayınlamadan önce

```text
Bu sayfayı yayınlamadan önce kontrol et:
- Telefonda ve bilgisayarda düzgün görünüyor mu?
- Çalışmayan bağlantı veya düğme var mı?
- Benim vermediğim, uydurulmuş bir bilgi (adres, telefon, yorum, rakam) var mı?
Bulduklarını listele. Emin olmadığın noktaları ayrıca belirt.
```

## Oturumu bitirirken

```text
Bugün ne yaptığımızı, hangi kararları aldığımızı ve sıradaki ilk işi kısa maddelerle özetle.
Yarım kalan veya dikkat edilmesi gereken bir şey varsa ayrıca yaz.
```

Bu özeti bir dosyada tutmak, ertesi gün kaldığın yerden devam etmeni kolaylaştırır: [9. bölüm](09-oturum-devamliligi.md)

## Unutma

Claude kendinden emin bir dille yanlış şey söyleyebilir. Bu istekler kontrolü kolaylaştırır, ama sonucu senin kontrol etmenin yerini almaz.

---

[← Önceki: Komutlar ve kısayollar](komutlar-ve-kisayollar.md) · [İçindekiler](../README.md) · [Sonraki: Sık sorulan sorular →](sss.md)

**Made By FALCREB**
