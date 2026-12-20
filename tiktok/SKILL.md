---
name: tiktok
description: Türkçe TikTok içeriği hazırlar. Sıfırdan kanca, senaryo, ekran yazısı, kapak, açıklama ve etiket yazar; hazır Reels veya Shorts videosunu TikTok'a uyarlar; yayın ayarlarını (tanıtım içeriği, yapay zeka etiketi, müzik) belirler ve yüklemeden önce denetler. Kullanıcı "TikTok videosu", "TikTok'a uyarla", "TikTok açıklaması", "TikTok kancası" veya "TikTok senaryosu" dediğinde kullan. TikTok filtresi/efekti yapmak ve TikTok reklam kampanyası kurmak için değildir.
---

# TikTok içerik skill'i

`<skill>` bu dosyanın klasörü, `<proje>` kullanıcının çalıştığı klasördür.

## 1. Başlamadan oku

- `<proje>/tiktok-marka.json`: marka adı, kullanıcı adı, hitap, konu sınırı, varsayılan çağrı, yasak ifadeler.
  Dosya yoksa bu bilgileri kullanıcıya tek mesajda sor, `<skill>/ornek/tiktok-marka.json` biçiminde oluştur.
- Yayın ayarı veya teknik sınır gerekiyorsa `<skill>/referans/kurallar.md`.

## 2. Değişmez kurallar

1. **Tek tek ilerle.** Bir gönderiyi hazırla, onay bekle, sonra diğerine geç.
2. **Onaysız yükleme, zamanlama, yorum veya mesaj yok.** Metnin onaylanması yayın onayı değildir; gün ve saatle birlikte ayrıca sor.
3. **Uydurma yok.** Rakam, ödül, vaka, müşteri adı veya sonuç garantisi yazılmaz. TikTok trendi, sesi veya izlenme rakamı da kaynaksız verilmez.
4. **Konu sınırına uy.** `konular` listesinin dışına çıkan istekte önce kullanıcıya sor.

## 3. Çağrı: Instagram'dakini kopyalama

"Yoruma X yazın, DM'den gönderelim" akışı Instagram'a özgüdür. TikTok'un kendi otomatik mesajları kişi **DM'den** yazınca çalışır ve uygun bir işletme hesabı ister.

| Durum | Çağrı |
|---|---|
| Varsayılan | Markanın `cagri` metni |
| Hesapta anahtar kelime yanıtı kurulmuş ve test edilmişse | "Bize DM'den X yazın" |
| Erişim odaklı bilgi videosu | Tek soru veya "Kaydedin, kendiniz deneyin" |

Açıklamadaki adres tıklanamaz, kısa yazılır. "Profildeki bağlantı" ancak bağlantının profilde göründüğü doğrulanırsa kullanılır. Videoya **gömülü** çağrı açıklamayla çelişiyorsa kullanıcıya söyle: açıklamayı değiştirmek gömülü yazıyı düzeltmez.

## 4. İş akışı

### A. Hazır videoyu uyarlama

1. Videoyu denetle:
   `python "<skill>/scripts/denetle.py" --video "<video.mp4>" --kare "<geçici klasör>"`
2. Üretilen karelere **gözle bak**. Kırmızı alanlarda TikTok düğmeleri ve açıklaması durur; kritik yazı orada kalmamalı.
3. Gömülü çağrıyı 3. bölüme göre kontrol et.
4. Başka platformun filigranı olan videoyu kullanma, özgün dosyayı iste.
5. Yeni açıklama yaz; Instagram metnini aynen yapıştırma.

### B. Sıfırdan video

1. Tek cümlelik vaadi yaz: "İzleyen, sonunda ... yapabilecek."
2. Birbirinden farklı **3 kanca** öner ve birini gerekçesiyle işaretle. Türler: kayıp, test, karşıtlık, yanlış bilinen, liste.
3. Kullanıcı kancayı seçince senaryoyu tabloyla yaz: `Süre | Ekran yazısı | Dış ses | Sahne`.
   - 0–2 sn: kanca hem ekranda hem seste. Logo, selamlama, giriş yok.
   - İlk 5 sn içinde neden izlemesi gerektiği belli olur.
   - Her 2–4 saniyede görüntüde bir değişiklik; her sahnede tek fikir.
   - Son 3–5 sn: tek çağrı.
   - Hedef 20–35 sn. Dış ses yaklaşık 2,3 kelime/sn; metni süreye göre say.
   - Sessiz izleyen de anlamalı: ana cümlelerin hepsi ekranda.
4. Bitmiş videoyu A akışındaki denetimden geçir.

## 5. Açıklama, kapak, etiket

- **İlk satır** arama cümlesini doğal biçimde taşır. Kancayı kelimesi kelimesine tekrar etmez.
- Toplam 150–400 karakter: ilk satır, 1–3 cümle fayda, tek çağrı.
- **3–5 etiket.** En az biri konu, biri kitle veya sektör. #keşfet, #fyp gibi genel etiketler kullanılmaz.
- **Kapak:** en fazla 6 kelime, yazı ortada; profil ızgarası kenarları kırpar.

## 6. Yayın ayarları

| Ayar | Karar |
|---|---|
| Ticari içerik açıklaması → **Kendi markanız** | Markayı, ürünü veya hizmeti tanıtan her videoda **açık**. Yalnız bilgi veren videoda kullanıcıya sor. |
| Yapay zeka etiketi | **Ses klonu** veya gerçekçi yapay zeka görüntüsü varsa **açık**. Genel TTS sesi + animasyonda zorunlu değil. |
| Müzik | Tanıtım içeriğinde Ticari Müzik Kütüphanesi (CML), vokalsiz, dış sesin altında. |

İlk iki etiket yayından sonra geri alınamaz; yüklemeden önce kullanıcıya tek satırda söyle.

## 7. Çıktı

Paylaşımın `metin.md` dosyasına ekle (varsa güncelle, diğer bölümlere dokunma):

````markdown
## TikTok
**Durum:** ONAY BEKLİYOR (<tarih>)
**Video:** `...` · **Kapak:** `...` · **Süre:** ... sn
```
<açıklama ve etiketler>
```
- **Ayarlar:** Tanıtım içeriği açık/kapalı · Yapay zeka etiketi açık/kapalı · Müzik: ...
- **Çağrı uyumu:** <gömülü çağrı ile açıklama uyumlu mu>
- **Yayın:** <gün, saat veya "belirlenmedi">
````

Ardından metni denetle:
`python "<skill>/scripts/denetle.py" --metin "<metin.md>" --marka "<proje>/tiktok-marka.json"`

`HATA` varsa düzelt; `UYARI` varsa ya düzelt ya da kullanıcıya nedenini söyle. Sonra metnin kendisini göster ve onay iste.

## 8. Yükleme ve sonrası

- Yükleme kullanıcının kendi TikTok oturumunda yapılır. Girişi ve doğrulama bulmacasını kullanıcı tamamlar.
- İzin ve sözleşme pencerelerini sormadan kabul etme.
- Son tıklamadan önce video, kapak, metin, ayarlar ve saati tek listede gösterip onay al.
- Sonucu kullanıcının TikTok Studio verisiyle değerlendir: ortalama izlenme süresi, sonuna kadar izleme, kaydetme, profil ziyareti. Tek videodan sonuç çıkarma; en az 5 video biriksin.
