# TikTok içerik skill'i (Türkçe)

Claude Code için Türkçe bir TikTok skill'i. Kanca, senaryo, açıklama ve etiket yazar; hazır Reels ya da Shorts videonuzu TikTok'a uyarlar; yayından önce metni ve videoyu denetler.

*A Turkish-language Claude Code skill for writing, adapting and pre-checking TikTok content.*

## Ne yapar?

- **Sıfırdan yazar:** 3 kanca önerir, seçtiğinizin senaryosunu saniye saniye hazırlar.
- **Uyarlar:** Instagram için hazırlanmış çağrıyı yakalar, TikTok'a uygun açıklama yazar.
- **Denetler:** Karakter ve etiket sayısı, yasak ifadeler, video oranı, kodek ve süre.
- **Güvenli alanı gösterir:** Videodan 5 kare alır, TikTok düğmelerinin kapattığı alanları kırmızıyla işaretler.
- **Yayın ayarlarını hatırlatır:** Tanıtım içeriği, yapay zeka etiketi ve müzik.

Siz onaylamadan hiçbir şey yüklememesi için yazıldı.

## Kurulum

Gerekenler: [Claude Code](https://claude.com/claude-code) ve Python 3.9+. Video denetimi için ayrıca [FFmpeg](https://ffmpeg.org/).

Bu depoyu indirin, içindeki `tiktok` klasörünü şuraya kopyalayın:

| Nerede kullanılacak | Klasör |
|---|---|
| Bütün projelerde | `~/.claude/skills/tiktok` |
| Tek projede | `<proje>/.claude/skills/tiktok` |

Sonra [`tiktok-marka.json`](tiktok/ornek/tiktok-marka.json) örneğini proje klasörünüze kopyalayıp kendi markanıza göre doldurun. Dosya yoksa skill bilgileri size sorar.

## Kullanım

Claude Code'a şöyle yazabilirsiniz:

- "Evde kahve demleme hakkında TikTok senaryosu yaz"
- "Bu Reels videosunu TikTok'a uyarla"
- "Bu video için TikTok açıklaması yaz"

Denetim betiği tek başına da çalışır:

```bash
python tiktok/scripts/denetle.py --metin tiktok/ornek/metin.md --marka tiktok/ornek/tiktok-marka.json
python tiktok/scripts/denetle.py --video video.mp4 --kare kareler
```

## Bilmeniz gerekenler

- TikTok kuralları değişir. [`kurallar.md`](tiktok/referans/kurallar.md) 20 Aralık 2026'da kontrol edildi; hangi bilginin resmî kaynaktan, hangisinin üçüncü taraftan geldiği dosyada yazıyor.
- Güvenli alan ölçüleri yaklaşıktır, kesin sınır değildir.
- Bu proje TikTok'a ait değildir ve TikTok tarafından desteklenmez.

## Lisans

[MIT](LICENSE) · Hazırlayan: [Vesta Dijital](https://vestadijital.com)
