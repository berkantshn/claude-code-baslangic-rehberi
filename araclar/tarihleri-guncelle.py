"""Sayfa tarihlerini git geçmişinden okuyup _config.yml'e yazar.

Neden gerekli: Site GitHub Pages'in klasik derlemesiyle üretiliyor ve orada
dosya tarihini git'ten okuyan eklenti kullanılamıyor. Bu yüzden her sayfanın
ilk yayın tarihi (date) ve son değişiklik tarihi (last_modified_at)
_config.yml içindeki "defaults" bölümünde tutulur. Bu tarihler sayfanın
altında "Son güncelleme" olarak, arama motorları için yapılandırılmış veride
ve site haritasında kullanılır.

Ne zaman çalıştırılır: Bir rehber sayfası değiştiğinde, commit'ten önce.
Henüz commit edilmemiş değişikliği olan sayfalar için bugünün tarihi yazılır.

Kullanım (repo kökünde):
    python araclar/tarihleri-guncelle.py

Yalnızca Python standart kütüphanesini kullanır.
"""

import datetime
import re
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
AYAR = KOK / "_config.yml"
ANA_SAYFA = "README.md"

# Bir "defaults" kaydı: scope satırı, "values:" satırı ve altındaki girintili satırlar.
KAYIT = re.compile(
    r'(?P<bas>^  - scope: \{ path: "(?P<yol>[^"]+)" \}\r?\n    values:\r?\n)'
    r"(?P<degerler>(?:^      .*\r?\n)*)",
    re.MULTILINE,
)
TARIH_SATIRI = re.compile(r"^      (?:date|last_modified_at): .*\r?\n", re.MULTILINE)


def git(*argumanlar):
    """Repo kökünde bir git komutu çalıştırır ve çıktısını döndürür."""
    sonuc = subprocess.run(
        ["git", *argumanlar], cwd=KOK, capture_output=True, text=True, encoding="utf-8"
    )
    if sonuc.returncode != 0:
        sys.exit(f"git komutu başarısız: git {' '.join(argumanlar)}\n{sonuc.stderr}")
    return sonuc.stdout.strip()


def ilk_tarih(yol):
    """Dosyanın repoya ilk eklendiği günü döndürür (yeni dosyada bugün)."""
    satirlar = git("log", "--diff-filter=A", "--follow", "--format=%cs", "--", yol).splitlines()
    return satirlar[-1] if satirlar else datetime.date.today().isoformat()


def son_tarih(yol):
    """Dosyanın son değiştiği günü döndürür; commit edilmemiş değişiklik varsa bugün."""
    if git("status", "--porcelain", "--", yol):
        return datetime.date.today().isoformat()
    return git("log", "-1", "--format=%cs", "--", yol) or datetime.date.today().isoformat()


def main():
    metin = AYAR.read_text(encoding="utf-8")
    satir_sonu = "\r\n" if "\r\n" in metin else "\n"

    # Önce tüm sayfaların tarihlerini topla.
    tarihler = {}
    for eslesme in KAYIT.finditer(metin):
        yol = eslesme.group("yol")
        if yol.endswith(".md") and (KOK / yol).is_file():
            tarihler[yol] = (ilk_tarih(yol), son_tarih(yol))

    if not tarihler:
        sys.exit("_config.yml içinde tarih yazılacak sayfa bulunamadı.")

    # Ana sayfa bütün bölümlerin açıklamalarını listelediği için onun son
    # güncellemesi, sitedeki en yeni değişikliktir.
    if ANA_SAYFA in tarihler:
        en_yeni = max(son for _, son in tarihler.values())
        tarihler[ANA_SAYFA] = (tarihler[ANA_SAYFA][0], en_yeni)

    def yeniden_yaz(eslesme):
        yol = eslesme.group("yol")
        if yol not in tarihler:
            return eslesme.group(0)
        ilk, son = tarihler[yol]
        degerler = TARIH_SATIRI.sub("", eslesme.group("degerler"))
        # Ana sayfaya "date" yazılmaz: yazılırsa paylaşım bilgisinde sayfa
        # "makale" olarak görünür, oysa ana sayfa bir site girişidir.
        # Tarihler tırnak içinde yazılır: tırnaksız yazılırsa YAML onları
        # tarih nesnesine çevirir ve Jekyll 3 derlemesi hata verir.
        eklenecek = "" if yol == ANA_SAYFA else f'      date: "{ilk}"{satir_sonu}'
        eklenecek += f'      last_modified_at: "{son}"{satir_sonu}'
        return eslesme.group("bas") + degerler + eklenecek

    yeni_metin = KAYIT.sub(yeniden_yaz, metin)

    for yol, (ilk, son) in sorted(tarihler.items()):
        print(f"{yol}: ilk {ilk}, son {son}")

    if yeni_metin == metin:
        print("Tarihler zaten güncel, _config.yml değişmedi.")
    else:
        AYAR.write_text(yeni_metin, encoding="utf-8", newline="")
        print("_config.yml güncellendi.")


if __name__ == "__main__":
    main()
