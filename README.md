# İngilizce YDT Rehberi ve Soru Analizi (2018–2026)

İngilizce YDT’de **80 soru için 120 dakikanız** var. Diyelim ki soruları sırayla çözdünüz ve 43. soruyu yeni bitirdiniz. Beş okuma parçası da geride kaldı. Peki okuyacağınız İngilizce metnin ne kadarı hâlâ önünüzde?

**Yarısından fazlası.** 2018–2026 arasındaki dokuz İngilizce YDT’de toplam 70.468 İngilizce kelime saydım. Bunların **40.312’si (%57,2) son 37 sorudaydı**. Bu hesaba çeviri sorularının Türkçe kısımları girmiyor.

Bu rehber için dokuz sınavdaki 720 soruyu tek tek inceledim. Parçalarla seçeneklerin uzunluğunu ayrı ayrı saydım, eski sınavlardaki kelimelerin nerelerde tekrar çıktığına baktım. Aşağıda soru sırasını izleyerek her bölümde neyle karşılaşacağınızı örneklerle anlattım. Bir de “Çıkmış YDT’leri bitirdim, şimdi ne çözeyim?” diyenler için YDT’yi 19 İngilizce YDS kitapçığıyla karşılaştırdım.

- [Soru dağılımı](#1den-80e-soru-dağılımı) ve [soru türlerine göre örnekler](#soru-soru-ydt)
- [Kelime tekrarları](#ydtde-kelime-tekrarları) ve [YDS karşılaştırması](#ydtye-hazırlanırken-yds-çözmeli-misiniz)
- [Deneme analizi](#deneme-analizi-ve-çalışma-notları) ve [çalışma kaynakları](#işinize-yarayabilecek-linkler)
- [Başvuru, puan hesabı ve tercihler](#başvuru-puan-hesabı-ve-tercihler)
- [Çıkmış sorular (PDF)](#yıllara-göre-ydt-kitapçıkları) ve [veriler (Excel ve CSV)](#veriler-yöntem-ve-kaynaklar)

> Bu repo, gerçek YDT metinlerinin bolca AI kullanımıyla analiz edilmesiyle hazırlandı. Bu bir referans kaynağı, veriler ve sunum kafa karıştırıcı olabilir, sitemizde [bu analizi baz alarak yazdığım daha anlaşılabilir yazılar](https://englishafl.site/ydt-yds-kaynaklari/) var.

## YDT’de dikkat çeken dört bulgu

- [Kitapçıklar ne kadar uzadı?](#ydt-kitapçıkları-ne-kadar-uzadı) 2024–2026’da önceki altı yıla göre sınav başına ortalama **1.190 İngilizce kelime** eklendi. Artışın üçte ikisi seçeneklerden geldi.
- [Soruları da sayınca hangi parça daha uzun?](#parçanın-uzunluğu-ve-altındaki-üç-soru) Aynı sınavdaki farklı uzunlukta parçaları ikişer ikişer karşılaştırdım. **87 karşılaştırmanın 30’unda** soruları ve seçenekleri ekleyince kısa parçanın toplam kelime sayısı daha yüksek çıktı.
- [Eski yanlış şıklar doğru cevap oluyor mu?](#eski-ydtlerdeki-yanlış-şıklar-sonraki-yıllarda-doğru-cevap-oluyor-mu) 2022–2026’da ilk dört sorunun **20 doğru cevabından 11’i** 2018’den itibaren önceki YDT’lerin herhangi bir sorusunda yanlış şık olarak aynı yazımla geçmişti.
- [Okuma sorusu başına hangi sınavda daha çok kelime düşüyor?](#ydtye-hazırlanırken-yds-çözmeli-misiniz) 2018–2026’da YDS’nin okuma parçaları her yıl daha uzundu. Soruları ve seçenekleri de sayınca **dokuz yılın yedisinde** soru başına YDT’de daha çok kelime düştü.

## 1’den 80’e soru dağılımı

**2018’den 2026’ya kadar** İngilizce YDT’de soru türlerinin sayısı ve sırası değişmedi. Tablodaki soru numaralarına tıklayarak ilgili bölümün örneklerine geçebilirsiniz. ([Veri](data/sinav_yapisi.csv))

Sınavın 80 soruluk olması, sıranın hep aynı kaldığı anlamına gelmiyor. Örneğin diyaloglar [2010 LYS-5’te](https://dokuman.osym.gov.tr/web/eskidosyalar/293.pdf) 71–75, [2016 LYS-5’te](https://dokuman.osym.gov.tr/pdfdokuman/2016/LYS/Sorular/LYS5_INGILIZCE26062016.pdf) bugünkü gibi 44–48, [2017 LYS-5’te](https://dokuman.osym.gov.tr/pdfdokuman/2017/OSYS/LYS/LYS5INGILIZCE18062017.pdf) ise 41–45. sorulardaydı. Bugünkü sıra 2018’de YDT’ye geçildiğinden beri kesintisiz devam ediyor.

| Sorular | Soru türü | Sayı |
| --- | --- | ---: |
| [1–4](#115-sorular-kelime-ve-dil-bilgisi) | Kelime bilgisi | 4 |
| [5](#115-sorular-kelime-ve-dil-bilgisi) | Phrasal verb | 1 |
| [6–8](#115-sorular-kelime-ve-dil-bilgisi) | Fiil yapıları (zaman, kip, edilgen yapı, fiilimsi, koşul) | 3 |
| [9–10](#edatlar-ve-kalıplar) | Edat | 2 |
| [11–12](#ydtde-bağlaç-soruları) | Tek boşluklu bağlaç | 2 |
| [13](#13-soruda-miktar-ifadeleri) | Miktar ifadesi, belirleyici veya belgisiz zamir | 1 |
| [14](#ydtde-bağlaç-soruları) | İkili bağlaç | 1 |
| [15](#edatlar-ve-kalıplar) | Edat öbeği | 1 |
| [16–20](#1620-sorular-boşluk-doldurma-cloze-testi) | Boşluk doldurma (cloze testi) | 5 |
| [21–28](#2128-sorular-cümle-tamamlama) | Cümle tamamlama | 8 |
| [29–43](#2943-sorular-okuma-parçaları) | Okuma parçaları (5 parça × 3 soru) | 15 |
| [44–48](#4448-sorular-diyalog-tamamlama) | Diyalog tamamlama | 5 |
| [49–53](#4953-sorular-anlamca-en-yakın-cümle-restatement) | Anlamca en yakın cümle | 5 |
| [54–58](#5458-sorular-duruma-uygun-düşen-ifade) | Duruma uygun düşen ifade | 5 |
| [59–63](#5963-sorular-paragraf-tamamlama) | Paragraf tamamlama | 5 |
| [64–69](#6475-sorular-çeviri) | İngilizceden Türkçeye çeviri | 6 |
| [70–75](#6475-sorular-çeviri) | Türkçeden İngilizceye çeviri | 6 |
| [76–80](#7680-sorular-anlam-bütünlüğünü-bozan-cümle) | Anlam bütünlüğünü bozan cümle | 5 |
| | **Toplam** | **80** |

Bağlaçları sayarken 11, 12 ve 14. sorulara bir de cloze testindeki bağlaç sorusunu ekleyin. Böylece her sınavda dört bağlaç sorusu çıkıyor. Tabloda sonuncusunu cloze testinin içinde saydım.

## Soru soru YDT

İngilizce örnekleri bu rehber için yazdım. Gerçek soruları [ÖSYM kitapçıklarında](#yıllara-göre-ydt-kitapçıkları) bulabilirsiniz.

### 1–15. sorular: Kelime ve dil bilgisi

Dokuz sınavda da ilk dört soruda sırasıyla aynı kelime türleri soruldu. Önce isim, sonra sıfat, zarf ve fiil. Dördüncü soruda şu cümleyi gördüğünüzü düşünün.

> *The new timetable was designed to _____ waiting times by running buses every five minutes instead of every twenty.*

Hem *reduce waiting times* hem *measure waiting times* doğru İngilizce. Otobüsler artık yirmi dakikada bir yerine beş dakikada bir kalkıyor. Yeni tarifeyle bekleme süresinin nasıl **azaltılacağı** (*reduce*) belli. Sürenin **ölçüleceğine** (*measure*) dair bir bilgi yok.

Beşinci soruda bu kez bir *phrasal verb* seçiyorsunuz. Örneğin *put off a meeting* ile *postpone a meeting* aynı anlama geliyor. İkisinde de toplantıyı erteliyorsunuz. Birini biliyorsanız diğerini hatırlamak kolaylaşıyor. [160 phrasal verb’ü](https://englishafl.site/sayfalar/ydt-phrasal-verb-listesi/) bu yüzden tek kelimelik karşılıklarıyla birlikte verdim.

#### Çift boşluklu sorularda ikinci sütun

İlk boşluğa ne geleceğini çıkaramadınız. İkincisinde *depend _____* var ve *on* arıyorsunuz. İkinci sütunda *on* tek bir seçenekte geçiyorsa ilk boşluk için de deneyeceğiniz tek bir ifade kaldı.

6–8. sorulardaki 27 fiil sorusunun 26’sı çift boşlukluydu. Tek istisna 2019’daki 8. soruydu. 9 ve 10. sorulardaki 18 edat sorusunun hepsinde iki boşluk vardı. **Bu 44 sorunun 44’ünde de** ilk sütunda beş farklı ifade, ikinci sütunda yine beş farklı ifade saydım. ([Veri](data/bolum_ic_yapilari.csv))

Peki 14. sorudaki ikili bağlaçlarda da öyle mi? 9 YDT’nin 6’sında ve 19 YDS’nin 6’sında ikinci sütunda aynı ifade iki kez geçti. İkinci boşluktan emin olsanız da elinizde iki seçenek kalabiliyor.

> *I don’t know _____ he’ll call _____ send a message.*

İkinci boşluktaki *or* hem *either … or* hem de *whether … or* ile uyumlu. Ama *either* kullansaydık *he’ll either call or send a message* derdik. Burada *I don’t know* ifadesinden sonra dolaylı bir soru geliyor. “Arayacak mı, mesaj mı atacak bilmiyorum” derken *I don’t know whether he’ll call or send a message* diyoruz.

#### YDT’de bağlaç soruları

2018–2026 arasındaki dokuz İngilizce YDT’nin her birinde **dört bağlaç sorusu** vardı. 11 ve 12. sorularda birer bağlaç, 14. soruda ikili bağlaç soruldu. Dördüncüsü 16–20 arasındaki cloze testinde yer aldı.

Bu 36 sorunun dokuzunda ikili bağlaç vardı. Kalan 27 sorunun **17’sinde zıtlık**, 5’inde sebep–sonuç, 4’ünde zaman, 1’inde koşul bildiren bağlaç doğru cevaptı. ([Veri](data/dil_bilgisi_baglac.csv))

Zıtlık en sık karşıma çıkan ilişkiydi. Şu üç cümlede de maç yağmura rağmen devam ediyor. Yağmurdan söz ederken kullanılan yapıya dikkat edin.

- *Although it was raining, the match continued.* **Although** ile bir yan cümle başlıyor. Öznesi *it*, yüklemi *was raining*.
- *Despite the rain, the match continued.* **Despite** burada bir isim öbeği alıyor. *Despite getting wet* örneğindeki gibi bir *-ing* biçimi de gelebilir.
- *It was raining. However, the match continued.* İlk cümle bitti. **However** ikinci cümleyi ilkine bağlayan bir zarf.

#### 13. soruda miktar ifadeleri

Boşluğa *little* mı, *few* mu geleceğini anlamak için sonraki isme bakın. *There is very little time left* derken *time* sayılamıyor. Aynı süreyi dakika cinsinden söylerseniz *There are very few minutes left* diyorsunuz.

#### Edatlar ve kalıplar

*On Monday* derken *on* günü belirtiyor. *Depend on* derken edatı fiille birlikte öğreniyorsunuz. *Depend* karşılığında “bağlı olmak” diyebildiğiniz hâlde sorudaki boşluk hâlâ boş kalabilir. 15. sorudaysa *because of* gibi birkaç kelimeden oluşan bir edat öbeği arıyorsunuz. *The match was cancelled because of the rain* cümlesinde *because of* yerine yalnızca *because* yazmak isterseniz devamını da değiştirmeniz gerekir: *because it was raining*.

9 ve 10. sorulardaki dört boşluğa cloze testindeki edatı da ekleyince sınav başına beş boşluk çıkıyor. 15. soruda ve cloze testinin bir başka boşluğunda edat öbeğinin tamamı soruluyor. Bu ikisini ayrı saydım.

2022–2026 YDT’lerindeki 25 edat boşluğunun 13’ünde aynı kullanıma daha önce rastladım. Her yıl için yalnızca önceki takvim yıllarında yapılan İngilizce YDT ve YDS’lere baktım. Örneğin 2024 YDT’sini 2018–2023 sınavlarıyla karşılaştırdım. ([Veri](data/dil_bilgisi_edat.csv))

Anlam temelli 14 boşluğun **12’sinde** aynı kullanım tekrarlanmıştı. Edatın belirli bir kelimeye bağlı olduğu 10 boşlukta ise **tek eşleşme** çıktı. Kalan boşlukta sorulan sabit ifade de eski sınavlarda aynı biçimde sorulmamıştı. Burada neyi tekrar saydığımız önemli. Bir edatın gün belirtmesi gibi geniş bir kullanımın tekrarlanması, aynı fiille aynı edatın yeniden sorulmasından daha olası.

<details>
<summary>9 YDT ve 19 YDS’de 150 bağlaç sorusu ve 159 edat boşluğu nasıl dağıldı?</summary>

Bağlaç sorularında yalnızca doğru cevabı saydım. *Either … or* gibi ikili bağlaçları yapılarına göre ayrı bir gruba aldım. Aynı cevabı bir de anlamına göre saymadım.

| Doğru cevap | YDT | YDT cloze | YDS | YDS cloze | Toplam |
| --- | ---: | ---: | ---: | ---: | ---: |
| Zıtlık | 10 | 7 | 30 | 16 | 63 |
| Sebep–sonuç | 4 | 1 | 19 | 16 | 40 |
| İkili bağlaç | 9 | 0 | 19 | 0 | 28 |
| Zaman | 3 | 1 | 2 | 2 | 8 |
| Koşul | 1 | 0 | 4 | 2 | 7 |
| Karşılaştırma | 0 | 0 | 2 | 0 | 2 |
| Ekleme / açıklama | 0 | 0 | 0 | 2 | 2 |
| **Toplam** | 27 | 9 | 76 | 38 | **150** |

YDT ve YDS sütunlarında cloze dışındaki sorular var. [EnglishAFL Bağlaçlar Listesi’nde](https://englishafl.site/sayfalar/ydt-baglaclar-listesi/) bu soruların seçeneklerinde geçen 79 bağlacı örnekleriyle bir araya getirdim.

YDT’de 9 ve 10. sorularda ikişer, cloze testinde bir edat boşluğu var. Böylece sınav başına beş boşluk çıkıyor. YDS’de iki cloze testi olduğu için bu sayı altı. Seçeneklerde edat öbeğinin tamamının verildiği soruları (örneğin YDT’de 15. soru) bu hesaba katmadım.

Son sütunda yalnızca 2022–2026 YDT’lerindeki 25 boşluk var. Bir kullanımı önceki yıllarda kaç kez görürsem göreyim, yeni sınavdaki her boşluk için en fazla bir eşleşme saydım.

| Edatın kullanımı | YDT | YDS | Toplam boşluk | Önceki YDT veya YDS’de aynı kullanım |
| --- | ---: | ---: | ---: | ---: |
| Anlam temelli | 25 | 66 | 91 | 12/14 |
| Kelimeye bağlı | 16 | 41 | 57 | 1/10 |
| Sabit ifade | 4 | 7 | 11 | 0/1 |
| **Toplam** | 45 | 114 | **159** | 13/25 |

Özellikle *depend on* gibi örneklerde kelimeyi edatıyla birlikte not almak işinize yarar. [250 edat kalıbını](https://englishafl.site/sayfalar/ydt-preposition-listesi/) çalışırken örnek cümledeki edatı kapatıp kendiniz tamamlamayı deneyebilirsiniz.

</details>

### 16–20. sorular: Boşluk doldurma (Cloze testi)

Cloze testinde aynı parçadaki beş boşluğu dolduruyorsunuz. En kısa metin 2021’de 105, en uzunu 2025’te 217 kelimeydi. Dokuz sınavın dokuzunda da birer **fiil yapısı, edat, edat öbeği ve bağlaç** soruldu. Kalan boşluğa yedi sınavda bir kelime, 2021 ve 2023’te bir phrasal verb geldi. Metinde bunların sırası değişebiliyor. ([Veri](data/cloze_bosluk_turleri.csv))

> *The island’s only ferry was out of service for a week. _____, visitors who had planned to travel by ferry had to change their plans.*

*However* mı, *Therefore* mu? İkinci cümlede anlatılan şey, ilk cümledeki olayın beklenen sonucu mu? Adanın tek feribotu bir hafta çalışmamış. O hafta feribotla gitmeyi düşünenlerin planlarını değiştirmesi de bunun sonucu. İkinci cümleye *Therefore* ile başlayabilirsiniz.

İkinci cümleyi *most visitors managed to reach the island on time* diye değiştirin. Şimdi *However* daha doğal.

### 21–28. sorular: Cümle tamamlama

72 sorunun 58’inde cümlenin sonunu, 14’ünde başını tamamlıyorsunuz. ([Veri](data/bolum_ic_yapilari.csv))

> *Although the library had started staying open two hours later each evening, _____.*

1. *the number of students visiting it in the evenings remained the same.*
2. *the staff posted the new hours on the library website.*

<details>
<summary>Hangi cümle <em>although</em> ile başlayan düşünceyi tamamlıyor?</summary>

İlki. Kütüphane daha geç kapanırsa akşamları daha çok öğrenci gelir diye beklersiniz. Oysa sayı aynı kalmış. İkinci seçenekte kütüphane yeni saatleri duyuruyor. Bunda beklentinin tersine giden bir şey var mı?

</details>

### 29–43. sorular: Okuma parçaları

Bu bölümde beş parça okuyup her biri için üç soru cevaplıyorsunuz. Bir denemede parçaların uzunluğunu karşılaştırırken şıkları da hesaba katın.

2019’da (38–40) Freud’un rüyalar hakkındaki görüşlerini, 2018’de (41–43) Amazon’daki ormansızlaşmayı anlatan birer parça çıktı. İkisi de **182 kelime**. Üçer soruyu da ekleyince aralarında **129 kelime** fark var.

<img src="charts/03-okuma-setleri.png" width="530" alt="Freud ve Amazon parçalarının ikisi de 182 kelime. Sorularla birlikte toplamları 375 ve 504 kelimeye çıkıyor.">

Farkın **124 kelimesi** seçeneklerden, kalan **5 kelimesi** soru köklerinden geliyor.

<details>
<summary>İki parçanın kelime sayılarını tabloda karşılaştırın</summary>

| Kelime sayısı | Freud ve rüyalar | Amazon’da ormansızlaşma |
| --- | ---: | ---: |
| Yıl ve sorular | 2019, 38–40 | 2018, 41–43 |
| Parça | 182 | 182 |
| 3 soru kökü | 29 | 34 |
| 15 seçenek | 164 | 288 |
| **Toplam** | **375** | **504** |

</details>

Dokuz YDT’deki 45 okuma parçasını topladım. **8.217 kelime** çıktı. Sonra bu parçaların altındaki seçenekleri topladım. ([Veri](data/okuma_parcalari_45.csv))

**8.177 kelime.**

Dokuz yılda aralarında yalnızca 40 kelime var. Okuma bölümünün %46,2’si parçalar, %46,0’ı seçenekler. Geri kalan 1.386 kelime (%7,8) soru köklerinde geçiyor.

45 parçanın 19’unda 15 seçeneğin toplamı parçadan uzundu. Birinde tam eşitti (2020, 38–40). 2021’de beş parçanın beşinde de seçenekler daha kısaydı. 2025’te beşinde de daha uzun.

#### Parçanın uzunluğu ve altındaki üç soru

2022’de 29–31. soruların parçası **154 kelimeyle** sınavın en kısa iki parçasından biriydi. Üç soruyu ve seçeneklerini ekleyince **417 kelimeyle** o yılın en uzun okuma grubu oldu. Aynı sınavda 41–43. soruların parçası 168 kelimeydi. Sorularla birlikte toplamı 325 kelimede kaldı.

Dokuz sınavın her birinde beş parçayı ikişer ikişer karşılaştırdım. Her sınavda 10 çift var. 90 çiftin üçünde parçalar eşit uzunluktaydı. Geriye 87 çift kaldı. **30’unda soruları ve seçenekleri ekleyince kısa parça daha uzun hâle geldi.** Denemede bir parçaya ne kadar zaman ayırdığınızı incelerken seçeneklerde geçirdiğiniz süreyi de hesaba katın.

#### Okuma sorularında anlamı değiştiren ayrıntılar

> *After the café stopped playing music, the average number of customers per weekday doubled.*

Parçaya göre hangisini söyleyebilirsiniz?

1. *On an average weekday, the café had fewer customers before the change.*
2. *The average number of customers per weekday doubled because the café stopped playing music.*

<details>
<summary>Hangi seçenek metne bir neden ekliyor?</summary>

İlkini söyleyebilirsiniz. Müşteri sayısı iki katına çıktıysa önceden daha az müşteri geliyordu.

İkinci seçenekte *after* yerini *because*’a bırakıyor. Kafe aynı gün fiyatlarını da düşürmüş olabilir. Bu durumda da parçadaki cümle doğru olurdu. Artışın müziğin kapatılmasından mı, fiyatların düşmesinden mi kaynaklandığını bilmiyoruz.

</details>

2024–2026 YDT’lerinde yapay zekâ, okuma bölümündeki 180 yanlış seçeneğin 70’ini “metnin desteklemediği bir bilgi ekleme” diye sınıflandırdı. En sık görülen bu etikete **45 sorunun 37’sinde** rastladım. Bu sayılardan öğrencilerin hangi hataları ne sıklıkla yaptığını çıkaramayız. ([Veri](data/okuma_celdirici_2024_2026.csv))

<details>
<summary>45 parçanın tamamı hangi konulardaydı?</summary>

Tabloda önce 2021’deki Louvre parçasıyla 2024’teki kadın avcılar parçasına bakın. Parçalar arasında yalnızca **17 kelime** fark var (186 ve 203). Seçeneklerde fark **224 kelimeye** çıkıyor (83 ve 307).

Dokuz yılın en uzun okuma parçası ise 2025’teki 29–31. sorularda. Veba ve genetik miras hakkındaki bu parça 230, altındaki seçenekler toplam 255 kelime.

Konu başlıklarını parçaları kolayca bulmanız için yazdım. Toplama her parçayı bir kez, altındaki üç soru kökünü ve 15 seçeneği kattım.

| Yıl | Sorular | Konu başlığı | Parça | 3 kök | 15 seçenek | Toplam |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 2018 | 29–31 | Satın alma ve duygular | 175 | 32 | 148 | 355 |
| 2018 | 32–34 | Motosiklet kaskında ekran | 178 | 30 | 149 | 357 |
| 2018 | 35–37 | Orkestranın gelişimi | 179 | 28 | 177 | 384 |
| 2018 | 38–40 | Dondurularak saklama | 152 | 29 | 186 | 367 |
| 2018 | 41–43 | Amazon’da ormansızlaşma | 182 | 34 | 288 | 504 |
| 2019 | 29–31 | Jesse Jackson ve sivil haklar | 177 | 29 | 142 | 348 |
| 2019 | 32–34 | Laboratuvarda beyin modeli | 192 | 32 | 190 | 414 |
| 2019 | 35–37 | Zapotek uygarlığı | 162 | 24 | 184 | 370 |
| 2019 | 38–40 | Freud ve rüyalar | 182 | 29 | 164 | 375 |
| 2019 | 41–43 | Ergoterapi | 170 | 29 | 163 | 362 |
| 2020 | 29–31 | Halüsinasyonlar | 183 | 20 | 162 | 365 |
| 2020 | 32–34 | İsveç coğrafyası | 181 | 36 | 160 | 377 |
| 2020 | 35–37 | Britanya’da ada kültürü | 220 | 38 | 128 | 386 |
| 2020 | 38–40 | Dinozor tüyleri | 181 | 33 | 181 | 395 |
| 2020 | 41–43 | Amerika’nın yerli halkları | 193 | 41 | 157 | 391 |
| 2021 | 29–31 | Louvre’da tablo hırsızlığı | 186 | 37 | 83 | 306 |
| 2021 | 32–34 | Sosyal medya ve yalnızlık | 199 | 25 | 156 | 380 |
| 2021 | 35–37 | Hititler | 185 | 24 | 136 | 345 |
| 2021 | 38–40 | Roma’da yapı teknikleri | 204 | 35 | 116 | 355 |
| 2021 | 41–43 | Sığırların davranışları | 161 | 30 | 127 | 318 |
| 2022 | 29–31 | Rosetta Taşı | 154 | 19 | 244 | 417 |
| 2022 | 32–34 | Memelilerde vücut ısısı | 164 | 29 | 165 | 358 |
| 2022 | 35–37 | İki dillilik ve beyin | 178 | 23 | 197 | 398 |
| 2022 | 38–40 | Biyolojik çeşitlilik | 154 | 25 | 202 | 381 |
| 2022 | 41–43 | Diyabet ve prediyabet | 168 | 30 | 127 | 325 |
| 2023 | 29–31 | İnsansı robotlar | 190 | 43 | 153 | 386 |
| 2023 | 32–34 | Hayvan takip teknolojileri | 184 | 31 | 178 | 393 |
| 2023 | 35–37 | Amerika’da ilk yerleşimler | 169 | 21 | 185 | 375 |
| 2023 | 38–40 | Şikâyet etmenin psikolojisi | 172 | 24 | 132 | 328 |
| 2023 | 41–43 | Sosyolojinin doğuşu | 165 | 30 | 116 | 311 |
| 2024 | 29–31 | Yaratıcılığın türleri | 227 | 31 | 220 | 478 |
| 2024 | 32–34 | Kral Arthur ve Camelot | 207 | 31 | 174 | 412 |
| 2024 | 35–37 | Antik patojenlerin DNA’sı | 173 | 33 | 212 | 418 |
| 2024 | 38–40 | Tarih öncesinde kadın avcılar | 203 | 29 | 307 | 539 |
| 2024 | 41–43 | Çocuk hekimliğinin tarihi | 195 | 49 | 242 | 486 |
| 2025 | 29–31 | Veba ve genetik miras | 230 | 31 | 255 | 516 |
| 2025 | 32–34 | Egan’ın öğrenme modeli | 206 | 38 | 270 | 514 |
| 2025 | 35–37 | İrade ve iç konuşma | 160 | 31 | 186 | 377 |
| 2025 | 38–40 | Doğal gıdalar ve sağlık | 174 | 30 | 190 | 394 |
| 2025 | 41–43 | Karate ustası Yamaguchi | 206 | 34 | 215 | 455 |
| 2026 | 29–31 | Dijital çağın riskleri | 179 | 41 | 153 | 373 |
| 2026 | 32–34 | Olimpiyatların ekonomisi | 175 | 27 | 240 | 442 |
| 2026 | 35–37 | Çocuk edebiyatının gelişimi | 173 | 30 | 216 | 419 |
| 2026 | 38–40 | Eğitimde üretken yapay zekâ | 154 | 35 | 205 | 394 |
| 2026 | 41–43 | Kara kutunun icadı | 215 | 26 | 196 | 437 |

</details>

[Soru dağılımına dön](#1den-80e-soru-dağılımı)

### 44–48. sorular: Diyalog tamamlama

> **Ece** — How are we getting to the concert?
>
> **Deniz** — _____
>
> **Ece** — Good idea. We won’t have to look for a parking space.

Boşluğa önce *Let’s drive there*, sonra *How about taking the metro?* yazın. İkisi de “Konsere nasıl gideceğiz?” sorusunu cevaplıyor. Hangisinden sonra Ece’nin park yeri aramayacaklarına sevinmesi daha doğal?

Metro önerisinden sonra. Ece’nin son sözü taksiye de uyabilirdi. Burada aracı tahmin etmeden de iki seçenekten birini eleyebiliyorsunuz.

45 diyaloğun 43’ünde boşluktan sonra en az bir replik daha vardı. İki cevap da önceki soruya uyuyorsa bir sonraki sözü sırayla ikisinin ardından okuyun. Konser örneğinde belirleyici ipucu park yeriyle ilgili cümleydi. ([Veri](data/bolum_ic_yapilari.csv))

2024–2026’daki 15 diyalogda yapay zekâ ilk incelemede 60 yanlış seçeneğin 31’ini “sonraki replikle uyuşmuyor” diye sınıflandırdı. Bir seçeneğin birden fazla kusuru olabilir. [Aynı seçenekler tekrar değerlendirildiğinde ne değişti?](#yanlış-seçenekler-nasıl-kuruluyor)

### 49–53. sorular: Anlamca en yakın cümle (Restatement)

Verilen cümledeki anlamı hangi seçeneğin koruduğunu arıyorsunuz. Örneğin iki olayın hangi sırayla gerçekleştiğini bilmek, aradan ne kadar zaman geçtiğini bildiğiniz anlamına gelmiyor.

> *The museum reopened only after the repairs were completed.*

Onarım pazartesi bitti, müze cuma günü açıldı. Yukarıdaki cümle bu durumda doğru olur. Peki hangi seçenek aynı anlamı koruyor?

1. *The museum did not reopen until the repairs were complete.*
2. *The museum reopened as soon as the repairs were completed.*

<details>
<summary>İki cümle arasında nasıl karar verebilirsiniz?</summary>

Birinci seçenek olayların sırasını koruyor. Müze açıldığında onarım bitmişti. İkinci cümledeki *as soon as* ise müzenin onarım biter bitmez açıldığını söylüyor. Sorudaki *only after* bize bu kadarını söylemiyor.

</details>

Dokuz sınavın ortalamasında verilen cümle 23,4 kelime, beş seçenek birlikte 126,7 kelime tutuyor. Her şıkkı baştan sona tekrar okumadan önce örnekteki *as soon as* gibi anlamı değiştiren ifadeleri işaretleyebilirsiniz. ([Veri](data/bolum_metin_yapisi.csv))

### 54–58. sorular: Duruma uygun düşen ifade

Bu sorularda size kısa bir olay anlatılıyor. O durumda karşınızdakine ne söyleyeceğinizi seçiyorsunuz. Özellikle son cümleyi dikkatli okuyun. Bazen sizden aynı anda iki şey isteniyor.

Diyelim ki bir arkadaşınız sizi cumartesi kahve içmeye çağırdı. O gün işiniz var. Soruda daveti nazikçe geri çevirip başka bir gün önermeniz isteniyor.

> *Thanks for asking, but I can’t make it on Saturday.*

Arkadaşınıza gerçekten böyle cevap verebilirsiniz. Ama soruda istenenlerden yalnızca birini yaptınız. Henüz başka bir gün önermediniz.

> *Thanks for asking, but I can’t make it on Saturday. How about Sunday afternoon?*

İkinci cevapta pazar öğleden sonrayı önerdiğiniz için iki koşulu da karşılıyorsunuz.

### 59–63. sorular: Paragraf tamamlama

45 sorunun 44’ünde boşluk paragrafın ortasındaydı. Birinde baştaydı. Sonunda boşluk olan tek bir soru yoktu. ([Veri](data/bolum_ic_yapilari.csv))

> *For years, the town had just one public library. _____ These two new branches now serve more than 3,000 readers a month.*

Boşluğa yalnızca kütüphanenin geçen yıl genişletildiğini yazarsanız, sonraki cümledeki *these two new branches* ifadesinin metinde bir karşılığı kalmaz.

> *Last year, the library opened one branch near the station and another by the river.*

Şimdi *these two new branches* ifadesinin hangi iki şubeyi anlattığı belli. Biri istasyonun, diğeri nehrin yanında.

### 64–75. sorular: Çeviri

64–69. sorularda İngilizce bir cümlenin Türkçe karşılığını, 70–75. sorularda Türkçe bir cümlenin İngilizce karşılığını seçiyorsunuz.

> *The researchers found that the treatment could reduce pain.*

1. Araştırmacılar tedavinin ağrıyı azaltabileceğini saptadı.
2. Araştırmacılar tedavinin ağrıyı azalttığını saptadı.

İlk çeviride *could* kelimesini nerede görüyorsunuz? “Azalt**abil**eceğini” sözcüğünün içinde. İkinci çeviride tedavinin ne yapabileceğinden söz edilmiyor. Araştırmacılar bu kez tedavinin ağrıyı gerçekten azalttığını söylüyor.

Örnekteki iki çeviride tek bir kelime değişti. Peki sınavdaki seçenekler birbirine ne kadar benziyor? Her soruda şıkları ikişer ikişer karşılaştırıp iki şıkta geçen farklı kelimelerin ne kadarının ortak olduğunu hesapladım.

Dokuz yılda seçenekler arasındaki ortalama kelime benzerliği İngilizceden Türkçeye çeviride **%51,4**, Türkçeden İngilizceye çeviride **%62,1** çıktı. Dokuz yılın her birinde İngilizce şıklar arasındaki benzerlik Türkçe şıklardakinden daha yüksekti. İki dilde kelimeler farklı biçimlerde çekimlendiği için bu oranlardan hangi yönde çevirinin daha zor olduğunu çıkaramayız. ([Veri](data/ceviri_ve_kisayollar.csv))

<img src="charts/04-ceviri-benzerligi.png" width="530" alt="Çeviride seçenekler en çok 2024’te birbirine benzedi. Ortalama benzerlik Türkçe seçeneklerde %65,1, İngilizce seçeneklerde %69,4 oldu.">

Aradaki fark 2019’da en büyüktü. Türkçe seçeneklerde benzerlik %38,6, İngilizce seçeneklerde %63,7’ydi. 2022’de iki oran birbirine yaklaştı (%51,5 ve %53,6). 2024’te ikisi de dokuz yılın en yüksek değerine ulaştı (**%65,1 ve %69,4**).

<details>
<summary>İki seçeneğin birbirine ne kadar benzediğini nasıl ölçtüm?</summary>

Beş seçeneği ikişer ikişer karşılaştırınca 10 farklı çift çıkıyor. Her çift için **Jaccard benzerliğini** hesapladım. Ortak kelime sayısını iki seçenekte geçen toplam farklı kelime sayısına böldüm. Örneğin 12 farklı kelimenin 9’u ortaksa benzerlik 9/12 = %75.

Kelimeleri küçük harfe çevirdim, Türkçede Türkçe harf kurallarını kullandım. Noktalamayı çıkardım, *the* gibi kelimeleri tuttum. Bir seçenekte birkaç kez geçen kelimeyi bir kez saydım. “Azaltabileceğini” ve “azalttığını” iki farklı kelime kabul ettim.

Her soruda 10 çiftin ortalamasını aldım. Yıllık sonuçlarda iki çeviri yönünü ayrı ayrı gösterdim.

</details>

### 76–80. sorular: Anlam bütünlüğünü bozan cümle

Son beş sorunun her birinde beş cümlelik bir paragraftan akışı bozan cümleyi çıkarıyorsunuz. Dokuz yıldaki 45 paragrafın uzunluğu **71–138 kelime** arasında değişiyor. Bir paragrafta ortalama **103 kelime** var. ([Veri](data/bolum_ic_yapilari.csv))

> **I.** To find out whether a new cycle lane had attracted more cyclists, the council counted bikes at the same junction every morning in May.
>
> **II.** The figures were almost twice as high as those recorded the previous May.
>
> **III.** Cyclists using the new lane also spent less time waiting at the junction because they had their own traffic light.
>
> **IV.** Before attributing the increase to the new lane, however, the council checked the weather records for both months.
>
> **V.** It turned out that the previous May had been unusually wet, which might have discouraged people from cycling.

III. cümle de aynı kavşaktan, aynı bisiklet yolundan söz ediyor. Hatta kırmızı ışıkta daha az beklemek o yolu tercih etmek için gayet iyi bir sebep. Peki IV. cümledeki *the increase* hangi artış?

**III. cümleyi çıkarıp II’den IV’e geçin.** Bisiklet sayısı neredeyse iki katına çıkmış. Belediye bu artışı yeni yola bağlamadan önce iki yılın mayıs aylarına ait hava kayıtlarını karşılaştırmış. III’te ise birden bisiklet sayısından bekleme süresine geçiyoruz.

**I. cümleden** şüpheleniyorsanız okumaya II’den başlayın. *The figures* hangi sayılar? Neyi saydıklarını I’den öğreniyoruz.

**V. cümleden** şüpheleniyorsanız IV’te durun. Belediye hava kayıtlarına baktı da ne gördü? Geçen mayısın olağandan yağışlı geçtiğini ancak V’te öğreniyoruz.

[Soru dağılımına dön](#1den-80e-soru-dağılımı)

## YDT kitapçıkları ne kadar uzadı?

2018–2023’te bir İngilizce YDT kitapçığında ortalama **7.433**, 2024–2026’da **8.623** İngilizce kelime vardı. Sınav başına yaklaşık **1.190 kelimelik artışın 787 kelimesi (%66,1) seçeneklerden** geliyor.

Dokuz yılın sayımında ortak parçaları bir kez, çeviri sorularının yalnızca İngilizce tarafını aldım. Bu sayılar basılı metnin uzunluğunu gösteriyor. Bir soruyu çözmenin ne kadar sürdüğünü buradan çıkaramayız. ([Veri](data/yillik_kelime_sayilari.csv))

Dönemleri ayırdığım yılı değiştirince de sonuç benzer. Son dönemi 2024 yerine 2021, 2022 veya 2023’ten başlatsam da artışın çoğu seçeneklerden geliyor.

<img src="charts/01-kitapcik-uzunlugu.png" width="530" alt="YDT’de kitapçık başına eklenen 1.190 İngilizce kelimenin yaklaşık 787’si seçeneklerde, geri kalanı soru köklerinde ve ortak parçalarda.">

Peki okuma bölümünde ne değişti? İlk altı sınavla son üç sınavın ortalamalarını karşılaştırdım. Beş parçanın toplamı **69 kelime** uzadı. Seçeneklere yaklaşık **278 kelime**, soru köklerine de **17 kelime** eklendi. Böylece okuma bölümü toplamda yaklaşık 364 kelime uzadı.

| Sınav başına ortalama | 2018–2023 | 2024–2026 |
| --- | ---: | ---: |
| Beş okuma parçası | 890 | 959 |
| Bu parçaların 75 seçeneği | 816 | 1.093,7 |
| 15 soru kökü | 148,3 | 165,3 |

<details>
<summary>2021 ve 2025 kitapçıklarını çözdüyseniz fark neden daha belirgin?</summary>

Dokuz sınav içinde okuma sorularının şıkları en kısa 2021’deydi. En uzun şıklar 2024’te, ikinci en uzun şıklar 2025’teydi. Bu iki kitapçıkta parçalar arasında yalnızca 41, seçenekler arasında 498 kelime fark var. Aşağıdaki tabloda yalnızca parçalar ve seçenekler var.

| Okuma bölümündeki kelime sayısı | 2021 | 2025 | Fark |
| --- | ---: | ---: | ---: |
| Beş okuma parçası | 935 | 976 | +41 |
| Bu parçaların 75 seçeneği | 618 | 1.116 | **+498** |

</details>

### Yıllara göre YDT kitapçıkları

Yıllara tıklayarak ilgili yılın İngilizce YDT kitapçığını ve cevap anahtarını ÖSYM’den PDF olarak indirebilirsiniz.

| Yıl | Okuma ve cloze parçaları | Soru kökleri | Seçenekler | Toplam |
| --- | ---: | ---: | ---: | ---: |
| [2018](https://dokuman.osym.gov.tr/pdfdokuman/2018/YKS/YDTING01072018.pdf) | 982 | 2.135 | 4.175 | **7.292** |
| [2019](https://dokuman.osym.gov.tr/pdfdokuman/2019/YKS/TSK/ydt_ingilizce_yks_2019_web.pdf) | 1.001 | 2.299 | 4.167 | **7.467** |
| [2020](https://dokuman.osym.gov.tr/pdfdokuman/2020/YKS/TSK/ydt_ingilizce_yks_2020.pdf) | 1.115 | 2.231 | 4.011 | **7.357** |
| [2021](https://dokuman.osym.gov.tr/pdfdokuman/2021/YKS/TSK/ydt_ingilizce_yks_2021.pdf) | 1.040 | 2.259 | 3.940 | **7.239** |
| [2022](https://dokuman.osym.gov.tr/pdfdokuman/2022/YKS/TSK/yks_2022_ydt_ingilizce.pdf) | 958 | 2.258 | 4.369 | **7.585** |
| [2023](https://dokuman.osym.gov.tr/pdfdokuman/2023/YKS/TSK/yks_ydt_ing_2023_kitapcik_Sp72a.pdf) | 1.022 | 2.472 | 4.164 | **7.658** |
| [2024](https://dokuman.osym.gov.tr/pdfdokuman/2024/YKS/TSK/yks_ydt_ing_2024_kitapcik_Sp865a.pdf) | 1.176 | 2.481 | 4.916 | **8.573** |
| [2025](https://dokuman.osym.gov.tr/pdfdokuman/2025/YKS/TSK/yks_ydt_ing_2025_kitapcik_Si42.pdf) | 1.193 | 2.543 | 5.022 | **8.758** |
| [2026](https://dokuman.osym.gov.tr/pdfdokuman/2026/YKS/TSK/ydt_ing_2026_kitapcik_Di55.pdf) | 1.017 | 2.687 | 4.835 | **8.539** |

En uzun kitapçık 2025’teydi. 2026’da soru kökleri uzadığı hâlde parçalar ve seçenekler kısaldığı için toplam kelime sayısı düştü. ([Veri](data/yillik_kelime_sayilari.csv))

### Hangi bölümler en çok uzadı?

18 bölümün dönem ortalamalarını karşılaştırdım. En çok uzayan altı bölüm aşağıda. Toplam artışın **%30,6’sı** tek başına okumadan geliyor. ([Veri](data/bolum_kelime_paylari.csv))

| Bölüm | Kitapçık başına eklenen İngilizce kelime |
| --- | ---: |
| Okuma | +363,7 |
| Diyalog tamamlama | +163,2 |
| Duruma uygun düşen ifade | +135,3 |
| Cümle tamamlama | +109,0 |
| Paragraf tamamlama | +108,8 |
| Türkçeden İngilizceye çeviri | +103,7 |

Okumadaki artışı 15 soruya, diyalogdaki artışı 5 soruya bölünce sıralama değişiyor. Soru başına **diyalogda yaklaşık 33**, **okumada 24** kelime eklenmiş.

## 43. sorudan sonra ne kadar metin kalıyor?

2018–2026 arasındaki dokuz İngilizce YDT kitapçığında 70.468 İngilizce kelime saydım. Bunların **40.312’si (%57,2) 43. sorudan sonra** geliyor. Birden fazla sorunun paylaştığı parçaları bir kez, çeviri sorularının yalnızca İngilizce tarafını saydım. ([Veri](data/bolum_kelime_paylari.csv))

Üstelik 44–63 arasındaki yirmi sorunun **yalnızca seçenekleri** dokuz yılda 17.596 kelime tutuyor. Okuma bölümünde parçaları, soru köklerini ve seçenekleri bir arada sayınca 17.780 kelime çıkıyor. Aradaki fark 184 kelime. Bir okuma parçası kadar.

### Soru sayısı ve metin uzunluğu

| Sorular | Soruların payı | İngilizce metnin payı | 9 yılda İngilizce kelime |
| --- | ---: | ---: | ---: |
| 1–28 | %35,0 | %17,6 | 12.376 |
| 29–43 (Okuma) | %18,8 | %25,2 | 17.780 |
| 44–63 (Diyalogdan paragraf tamamlamaya) | %25,0 | **%38,6** | 27.184 |
| 64–80 | %21,3 | %18,6 | 13.128 |

44–63 arasında soruların dörtte biri, İngilizce kelimelerin üçte birinden fazlası var. Bu tablodan ideal bir süre dağılımı çıkmıyor. Örneğin çeviride Türkçe cümleleri de okuyorsunuz ama o kelimeler tabloda yok.

### Soru başına en çok metin düşen bölümler

Bir okuma parçasını üç soru paylaşıyor. Parçanın üçte birini, soru kökünü ve seçenekleri birlikte sayınca okuma bölümü beşinci sıraya geliyor.

| Bölüm | Soru başına İngilizce kelime |
| --- | ---: |
| Paragraf tamamlama | 166,6 |
| Anlamca en yakın cümle | 150,1 |
| Diyalog tamamlama | 146,1 |
| Duruma uygun düşen ifade | 141,3 |
| Okuma | 131,7 |

Okumadan hemen sonra gelen **dört bölümün dördünde de** soru başına daha fazla İngilizce var. Örneğin paragraf tamamlamada paragraf ortalama 78,6 kelime, beş seçeneğin toplamı da 88 kelime. Sonraki soruda yepyeni bir paragraf var.

<img src="charts/02-bolum-metin-yapisi.png" width="530" alt="Soru başına ortalama İngilizce kelime sayısında paragraf tamamlama 166,6 ile ilk, okuma 131,7 ile beşinci sırada.">

## YDT’de sorulan kelimeler İngilizcede ne kadar yaygın?

2018–2026 arasındaki dokuz İngilizce YDT’nin ilk dört sorusuna baktım. Bu 36 sorunun **20’sinde** doğru cevap, genel İngilizcede ortalama **100 bin kelimede en az bir kez** kullanılan bir kelimeydi.

Üç soruda birer yanlış seçeneğin sıklığını bulamadım. Kalan 33 sorunun 9’unda doğru cevap beş seçenek arasında en sık, **yalnızca ikisinde** en seyrek kullanılan kelimeydi. Diğer 22 soruda sıralamanın ortasındaydı.

<img src="charts/06-kelime-sikligi.png" width="530" alt="33 soruda doğru cevap 9 kez en sık, 2 kez en seyrek kullanılan kelimeydi. 22 soruda arada kaldı.">

Elbette bu sayılardan soruların ne kadar zor olduğunu anlayamayız. Sık sık karşınıza çıkan bir kelimenin bile soruda kullanılan anlamını ilk kez görüyor olabilirsiniz. [Yıllara göre veriler (CSV)](data/kelime_sikligi.csv) ve [sayım yöntemi](data/README.md#kelime-sıklığı).

## YDT’de kelime tekrarları

Burada yalnızca ilk dört soruya baktım. Beşinci sorudaki phrasal verb’leri bu sayıya katmadım.

2022–2026 İngilizce YDT’lerinin ilk dört sorusunda **100 seçeneğin 46’sı, 20 doğru cevabın 12’si** önceki YDT’lerde birebir aynı yazımla geçmişti. ([Veri](data/kelime_tekrarlari.csv))

| YDT | Daha önce geçen seçenek | Daha önce geçen doğru cevap |
| --- | ---: | ---: |
| 2022 | 6/20 | 3/4 |
| 2023 | 12/20 | 2/4 |
| 2024 | 8/20 | 3/4 |
| 2025 | 9/20 | 3/4 |
| **2026** | **11/20** | **1/4** |
| **Toplam** | **46/100** | **12/20** |

Her yılın seçeneklerini 2018’den başlayarak o yıldan önceki bütün İngilizce YDT’lerde aradım. 2022 için 2018–2021’e, 2026 için 2018–2025’e baktım. **2026’da** yirmi seçeneğin yarısından fazlasını eski kitapçıklarda buldum. Dört doğru cevaptan ise yalnızca birini.

### Benzer sıklıktaki kelimelerden hangisi daha önce çıkmış?

İngilizcede sık kullanılan bir kelimeye eski sınavlarda da rastlamamız doğal. Bunun etkisini azaltmak için aynı sorudaki seçenekleri karşılaştırdım.

2022–2026’daki 20 kelime sorusunun her birinde doğru cevaba kullanım sıklığı bakımından en yakın yanlış şıkkı seçtim. Bir kelimenin diğerinin iki katından daha sık kullanıldığı çiftleri eleyince **14 soru** kaldı. Her çifti o sınavdan önceki dört YDT’de aradım.

**6 soruda yalnızca doğru cevap, 4 soruda yalnızca yanlış seçenek** daha önce geçmişti. Bir soruda ikisini de buldum, üçünde ikisini de bulamadım. Aradaki iki soruluk fark, eski bir sınavdan hatırladığınız şıkkı tercih etmek için zayıf bir gerekçe. [Yıllık sonuçlar (CSV)](data/kelime_eslestirme.csv) ve [eşleştirme yöntemi](data/README.md#benzer-sıklıktaki-seçenekler).

### Eski YDT’lerdeki yanlış şıklar sonraki yıllarda doğru cevap oluyor mu?

2022–2026’da ilk dört sorunun 20 doğru cevabından **3’ü** daha önce yine ilk dört soruda yanlış şık olarak çıkmıştı. 2018’den itibaren önceki kitapçıkların bütün sorularındaki yanlış şıklara bakınca sayı **11’e** çıkıyor. Bu 11 kelimenin 7’sine metinlerde veya soru köklerinde de rastladım.

| Önceki YDT’lerde aynı yazımla nerede geçti? | 100 seçenekten | 20 doğru cevaptan |
| --- | ---: | ---: |
| İlk dört sorunun yanlış şıklarında | 8 | 3 |
| Herhangi bir sorunun yanlış şıklarında | 37 | 11 |
| Kitapçığın herhangi bir yerinde | 46 | 12 |

Her satır bir üsttekini de kapsıyor. Aynı kelime eski sınavlarda kaç kez geçerse geçsin, yeni sınavda bulunduğu seçenek için tek eşleşme saydım. ([Veri](data/kelime_tekrarlari.csv))

100 seçeneğin 18’i ve 20 doğru cevabın 4’ü eski YDT’lerde **yalnızca yanlış şıklarda** geçmişti. Örneğin bir kelime eski bir sınavda hem yanlış şıkta hem okuma parçasında geçtiyse bu sayıya girmiyor.

*Go* ve *went* gibi aynı kelimenin farklı biçimlerini de eşleşme sayarsak sayı 18’den 20 seçeneğe, 4’ten 6 doğru cevaba çıkıyor. [Sayım yöntemi](data/README.md#ek-yöntem-ayrıntıları)

Önceki sınavların herhangi bir yanlış şıkkında geçen doğru cevap sayısı 2022’den itibaren sırasıyla **3, 2, 3, 3 ve 0**. Örneğin 2026’da eski sınavların bütün yanlış şıklarını tarasanız bile dört doğru cevaptan hiçbirini aynı yazımla bulamazdınız.

Bir kelimeyi eski bir yanlış şıkta görünce, hangi cümlede doğru cevap olabileceğini düşünün. Otobüs örneğine tekrar bakalım.

> *The new timetable was designed to _____ waiting times by running buses every five minutes instead of every twenty.*

Seferler sıklaştığı için burada *reduce* (azaltmak) uygun. Peki cümleyi nasıl değiştirirsek *measure* (ölçmek) doğru cevap olur?

<details>
<summary>Cümleyi biraz değiştirelim</summary>

*To find out how long passengers waited, the researchers used stopwatches to _____ waiting times at each bus stop.*

Bu kez araştırmacılar her durakta kaç dakika beklendiğini **ölçüyorlar**. Cevap *measure*.

</details>

Bir kelimenin anlamını bildiğiniz hâlde iki şık arasında kalıyorsanız [YDT kelime listesindeki örnek cümlelere](https://englishafl.site/sayfalar/ydt-kelime-listesi/) de bakın. Cümlede kelimenin yerini kapatıp hangi ifadelerin sizi cevaba götürdüğünü bulmayı deneyebilirsiniz.

<details>
<summary>Eski sınavlardan 1.300 kelime seçseydik kaç doğru cevabı bulurduk?</summary>

2022’den 2026’ya kadar her sınav için iki liste hazırladım. Yalnızca önceki yılların YDT ve YDS kitapçıklarını kullandım. Bunlar bu karşılaştırma için hazırladığım listeler. İndirebileceğiniz PDF ve Anki destesini burada test etmedim.

İlk listeye en çok farklı sınavda geçen 1.300 kelimeyi aldım. İkinci listeyi hazırlarken temel kelimeleri, özel adları ve yalnızca bir sınavda karşıma çıkan seyrek alan terimlerini eledim. Böylece ilk listeye giremeyen bazı kelimelere yer açıldı.

Beş sınavdaki 20 doğru cevabın **7’si ilk listede, 11’i ikinci listede** vardı. Okuma parçalarında ise tam tersi oldu. İlk listedeki kelimeler metnin yaklaşık dörtte üçünü, ikinci listedekiler yalnızca altıda birini oluşturuyordu. Sık kullanılan bir kelimeyi listeden çıkarınca parçada geçtiği her yerde bir eşleşme kaybediyorsunuz.

Bu hesapta önceki sınavlarda karşılaştığım çekimli biçimleri de kabul ettim. [Yıllık sonuçlar (CSV)](data/kelime_tekrarlari.csv) ve [kelime seçme yöntemi](data/README.md#ek-yöntem-ayrıntıları).

</details>

## Yanlış seçenekler nasıl kuruluyor?

2024–2026 İngilizce YDT’lerinde sekiz bölümdeki 165 sorunun 660 yanlış seçeneğini yapay zekâyla sınıflandırdım. Her yanlış seçenek için tek bir ana gerekçe seçildi. Öğrencilerin hangi şıkkı neden işaretlediğini bilmiyoruz. ([Veri](data/celdirici_ozet_2024_2026.csv))

Bir örnek düşünün. “Konsere nasıl gidelim?” sorusuna “Konserden sonra yemek yiyelim mi?” cevabını verirseniz hem soruyu yanıtsız bırakır hem de konuyu değiştirirsiniz. Sınıflandırmada bunlar iki ayrı etiket. Hangisini öncelediğiniz sayıları değiştiriyor.

İlk sınıflandırmada “sonraki replikle uyuşmuyor” etiketi 15 diyaloğun tamamında en az bir kez kullanıldı. Aynı soruları ilk etiketleri göstermeden Gemini Helium’a verdiğimde bu sayı **12’ye** düştü. İki değerlendirmede 60 yanlış seçeneğin 49’u aynı etiketi aldı. Dolayısıyla her diyalogda bu yolla bir şık eleyebileceğinizi söyleyemem. [İki sınıflandırmanın karşılaştırması](data/README.md#diyaloglarda-ikinci-bir-kontrol)

<details>
<summary>Sekiz bölümde en sık görülen çeldiriciler</summary>

Tablonun son sütunu ilk çalışmada iki yapay zekânın ayrı ayrı değerlendirdiği 35 soruya ait. Diyalog satırındaki 10/12, bu örneklemdeki üç sorunun 12 yanlış seçeneğini kapsıyor. Yukarıdaki 49/60 ise daha sonra 15 diyaloğun tamamıyla yaptığım karşılaştırma.

Model her yanlış seçeneğe bir ana etiket verdi. Bir soruda üç seçenek aynı etiketi aldıysa “Yanlış seçenek” sütununa üç, “Soru” sütununa bir ekledim.

| Bölüm | En sık görülen model etiketi | Yanlış seçenek | Soru | Bölümdeki etiket uyumu |
| --- | --- | ---: | ---: | ---: |
| Cümle tamamlama | Konu veya anlam bağlantısı kopuyor | 69/96 | 23/24 | 20/20 |
| Okuma | Metnin desteklemediği bilgi ekleniyor | 70/180 | 37/45 | 33/36 |
| Diyalog | Sonraki replikle uyuşmuyor | 31/60 | 15/15 | 10/12 |
| Anlamca en yakın cümle | Bağlacın kurduğu ilişki değişiyor | 17/60 | 10/15 | 10/12 |
| Duruma uygun düşen ifade | İletişim amacı bozuluyor | 23/60 | 9/15 | 13/16 |
| Paragraf tamamlama | Sonraki cümleyle bağlantı kopuyor | 21/60 | 6/15 | 12/12 |
| İngilizceden Türkçeye çeviri | Özne değişiyor | 20/72 | 12/18 | 13/16 |
| Türkçeden İngilizceye çeviri | Bağlaç veya yan cümle değişiyor | 30/72 | 16/18 | 14/16 |

Örneğin paragraf tamamlamada sonraki cümleyle bağlantının koptuğu **21/60** seçenek **6/15** soruda toplanmış. Konudan sapma daha az seçenekte (**17/60**) ama daha fazla soruda (**8/15**) karşımıza çıkıyor.

**Son sütun nasıl okunur?** İkinci model, ilk etiketleri görmeden okuma bölümündeki 36 yanlış seçeneği değerlendirdi. İki model 33 seçenekte aynı etiketi verdi. Bu sütundaki 33/36, okuma bölümünde yeniden incelenen tüm seçenekleri kapsıyor.

Sekiz bölümden seçilen 35 sorunun 140 yanlış seçeneğinde iki modelin etiketleri **125 kez örtüştü (%89,3)**. Bu bir uyum ölçüsü. İki model aynı hatayı da yapabilir. Sınıflandırma yönergesinde örnek olarak geçen iki soruyu hesaptan çıkarınca uyum %88,6 oluyor. [Sınıflandırma yöntemi](data/README.md#yanlış-seçenekler-nasıl-sınıflandırıldı)

</details>

## YDT’ye hazırlanırken YDS çözmeli misiniz?

Evet. ÖSYM’nin hazırladığı YDS kitapçıkları özellikle okuma ve cloze sorularında daha fazla pratik yapmak isteyenler için iyi birer deneme kaynağı. Yalnız, iki sınavda aynı sayıda soru olması süreyi de aynı şekilde kullanacağınız anlamına gelmiyor.

| | YDT | YDS |
| --- | --- | --- |
| Amaç | YKS’de DİL puanıyla tercih yapmak | Akademik veya mesleki amaçlarla yabancı dil düzeyini belgelemek |
| Soru sayısı | 80 | 80 |
| Süre | 120 dakika | 180 dakika |
| Yanlış cevaplar | 4 yanlış 1 doğruyu götürür. | Yanlışlar doğruları götürmez. |

Yabancı Dil Bilgisi Seviye Tespit Sınavı’nda (YDS) fazladan beş okuma, beş de cloze sorusu var. YDT’de beş kez karşınıza çıkan duruma uygun ifade sorularına ise YDS’de hiç rastlamıyorsunuz. Tabloda yalnızca soru sayısı değişen bölümler var. ([Veri](data/sinav_yapisi.csv))

| Soru türü | YDT | YDS |
| --- | ---: | ---: |
| Okuma | 15 | 20 |
| Cloze testi | 5 | 10 |
| Cümle tamamlama | 8 | 10 |
| Kelime | 4 | 5 |
| Tek boşluklu bağlaç (cloze dışında) | 2 | 3 |
| Çeviri (iki yön toplamı) | 12 | 6 |
| Anlamca en yakın cümle | 5 | 4 |
| Paragraf tamamlama | 5 | 4 |
| Duruma uygun düşen ifade | 5 | 0 |
| Miktar ifadesi, belirleyici veya belgisiz zamir | 1 | 0 |

### YDT ve YDS’de okuma sorusu başına kaç kelime düşüyor?

2018–2026 arasında dokuz yılın dokuzunda da YDS’nin okuma parçaları ortalama olarak daha uzundu. Yıllık ortalamaları karşılaştırınca YDS’de parça başına **215,1**, YDT’de **182,8** kelime düşüyor. ([Veri](data/ydt_yds_karsilastirma.csv))

Parçanın altındaki soruları da sayınca iş değişiyor. **Dokuz yılın yedisinde soru başına daha çok İngilizce YDT’de çıktı.** YDT’de ortalama **131,8**, YDS’de **126,0** kelime. YDS’nin öne geçtiği iki yıl 2019 ve 2023.

YDS’de aynı parçayı dört soru paylaşıyor, YDT’de üç. Parçayı, soru köklerini ve seçenekleri birer kez sayıp toplamı YDS’de dörde, YDT’de üçe bölüyorum.

Bu hesap 45 YDT ve 95 YDS parçasının tamamını kapsıyor. Kelime sayısından hangi sınavın daha zor olduğunu çıkaramayız. ([Oturum verileri](data/okuma_oturumlari.csv))

<img src="charts/05-ydt-yds-okuma.png" width="530" alt="Dokuz yılın tamamında YDS’nin okuma parçaları daha uzun. Soru başına düşen İngilizce metin ise yedi yılda YDT’de daha fazla.">

### YDT’nin kelimeleri eski YDS’lerde de var mı?

19 YDS’nin tamamını tararsanız elinizde 9 YDT’ye göre çok daha fazla metin olur. Peki her yıl iki sınavdan da eşit sayıda kelime seçseydik 2022–2026 YDT’lerinin ilk dört sorusundaki 100 seçeneğin kaçına aynı yazımla rastlardık?

Her yıl için bir YDT ve bir YDS kitapçığından eşit sayıda kelime seçtiğimizi düşünün. Seçimi kitapçığın herhangi bir yerinden yaparsak 100 seçeneğin yaklaşık **55’ine YDS’de, 45’ine YDT’de** rastlamayı bekliyoruz. Yalnızca kelime sorularının şıklarına bakarsak sonuç tersine dönüyor. Eski YDT’lerde yaklaşık **10**, eski YDS’lerde **7** eşleşme bekliyoruz.

Burada kelime sayısını eşitledim. İki sınavda soru türlerinin dağılımı hâlâ farklı. Bu ortalamalar tek bir sınavda kaç kelimeyle karşılaşacağınızı söylemiyor. Örneğin 2026’nın 20 seçeneğini eski kitapçıkların tümünden eşit sayıda kelime seçerek aradığımda bu kez YDT öne geçti. [Yıllara göre sonuçlar](data/README.md#yıllara-göre-beklenen-eşleşmeler)

<details>
<summary>YDT ve YDS için kelime sayısını nasıl eşitledim?</summary>

Önceki YDT’lerin tamamını taradığımda bulduğum [46 eşleşme](#ydtde-kelime-tekrarları) doğrudan sayım. 44,90 ise daha az kelime seçseydik kaç eşleşme bulacağımızın ortalaması.

YDS’de beş kelime sorusunun toplam 25 seçeneği var, YDT’de dört sorunun 20 seçeneği. YDS’deki 25 seçeneği ayrı ayrı kâğıtlara yazıp bir torbaya attığınızı düşünün. Çektiğiniz kâğıdı geri koymadan 20 tane seçiyorsunuz.

Aradığınız kelime tek bir kâğıtta yazılıysa onu çekme olasılığınız 20/25. İki kâğıtta yazılıysa en az birini çekme ihtimaliniz artıyor. Bu hesabı yapmak için kullanılan dağılımın adı hipergeometrik dağılım.

Her kelimenin önceki yıllardan en az birinde karşıma çıkma olasılığını hesapladım. Bu olasılıkları toplayınca 100 seçenekte beklenen eşleşme sayısını buldum. Tabloda kesirli bir seçenek sayısı görmenizin sebebi bu.

| Önceki sınavlarda aradığım yer | Yılda alınan kelime | YDT / 100 | YDS / 100 |
| --- | ---: | ---: | ---: |
| Tüm İngilizce metin | 7.103 | 44,90 | 54,50 |
| Parçalar ve soru kökleri | 3.119 | 23,06 | 26,65 |
| Tüm İngilizce seçenekler | 3.564 | 35,05 | 45,22 |
| Yalnızca okuma parçaları | 818–866 | 9,42 | 12,25 |
| Yalnızca kelime sorularının seçenekleri | 20 | 10,00 | 6,69 |

Her hedef YDT için önceki her takvim yılından bir YDT ve bir YDS seçildiğini varsaydım. Aynı yıl birden çok YDS yapıldıysa oturumlara eşit ağırlık verdim. Her satırda iki taraftan da alabileceğim kelime sayısını en kısa örnek belirledi. Okuma parçalarında bu sınır hedef yıla göre 818 ile 866 arasında değişti. Satırlar yer yer aynı kelimeleri kapsadığı için sonuçları birbirine eklemeyin.

</details>

YDS’yi deneme olarak çözecekseniz sonuçları bölüm bölüm karşılaştırın. Örneğin YDS’de bir okuma parçasına daha fazla zaman ayırdığınızı fark ettiğinizde dördüncü soruyu da hesaba katın. Süre provası içinse birkaç çıkmış YDT’yi sona saklayın. 120 dakikanın size yetip yetmediğini o sınavları süre tutarak çözünce daha iyi görürsünüz.

## Deneme analizi ve çalışma notları

Son denemenizde yanlış yaptığınız bir soruyu açın. Çözümüne bakmadan önce seçeneği işaretlemenize neden olan kelimelerin altını çizin. Sonra bu kelimelerin karşılığını metinde arayın.

Müze örneğine dönelim.

> *The museum reopened only after the repairs were completed.*

Diyelim ki *The museum reopened as soon as the repairs were completed* seçeneğini işaretlediniz. Deneme defterinize şu notu düşebilirsiniz.

> Onarım bittikten sonra açıldığını okudum. Cevapta ise onarım biter bitmez açıldığını söyledim.

### Süre nerede gidiyor?

Soruları sırayla çözüyorsanız bir sonraki denemede **29, 44, 64 ve 76. sorulara** başlarken saati kitapçığın kenarına yazın. Örneğin 29 ile 44 arasındaki süreyi beş okuma parçasına ve sorularına, 64 ile 76 arasını çeviriye ayırdınız.

Okuma parçalarını bitirdiğinizde sınavın yarısını geçmiş olursunuz. Oysa [dokuz YDT’deki İngilizce kelimelerin %57,2’si](#43-sorudan-sonra-ne-kadar-metin-kalıyor) hâlâ önünüzde. Bu orandan kaç dakikanız kalması gerektiğini çıkaramazsınız. Özellikle çeviride Türkçe metinleri de okuyorsunuz.

Bir parçaya dönüp duruyorsanız denemeden sonra aynı üç soruyu bir kez de süre tutmadan çözün. Her dönüşte neyi aradığınızı söylemeye çalışın. “Yazarın bu görüşe katılıp katılmadığını arıyorum” diyorsanız hangi satıra döneceğinizi bulmak daha kolay.

### Son iki seçenek arasında kaldığınızda

Denemede uzun süre düşündüğünüz bir soruyu seçin. Cevap anahtarına bakmadan önce iki seçeneğin ayrıldığı yeri işaretleyin. Birinin doğru, diğerinin yanlış olacağı bir örnek bulabiliyor musunuz?

Konser örneğini hatırlayın. “Konsere nasıl gidelim?” sorusuna hem “Arabayla gidelim.” hem de “Metroya binelim.” diye cevap verebilirsiniz. Arkadaşınızın “İyi fikir, park yeri aramak zorunda kalmayız.” dediğini duyunca hangisinden vazgeçersiniz?

### Netleriniz aynı kalıyorsa

Son iki denemenizde boş bıraktığınız sorulara bakın. Kaçına sıra gelmedi? Kaçını okuyup geçtiniz? Süre bittikten sonra cevap anahtarını açmadan çözebildiklerinizi ayrıca işaretleyin.

Diyelim ki iki denemede de son beş sorunuz boş. Birinde bu sorulara yetişemediniz ve sonradan hepsini çözdünüz. Diğerinde vaktiniz vardı ama paragrafın akışını hangi cümlenin bozduğunu bulamadınız. İlkinde süreyi hangi bölümde harcadığınıza bakın. İkincisinde şüphelendiğiniz cümleyi çıkarıp öncesiyle sonrasını art arda okuyun. İki cümle birbirine nasıl bağlanıyor?

Okurken de bunu deneyebilirsiniz. Bir paragrafın ortasından bir cümleyi kapatın. Öncesini ve sonrasını okuyunca arada neyin eksik olduğunu anlayabiliyor musunuz?

## Başvuru, puan hesabı ve tercihler

Bu bölüm [2026 YKS Kılavuzu’na](https://www.osym.gov.tr/2026yuksekogretim-kurumlari-sinavi-yks-kilavuzu) dayanıyor. Başvuru yapacağınız yılın koşullarını ayrıca kontrol edin.

**Lisede dil sınıfında okumanız gerekmiyor.** Lise son sınıf öğrencileri, mezunlar ve YKS başvuru koşullarını sağlayan diğer adaylar Yabancı Dil Testi’ne (YDT) girebilir. Aynı yıl İngilizce, Almanca, Arapça, Fransızca ve Rusça arasından **yalnızca bir dil** seçebilirsiniz.

YDT, Yükseköğretim Kurumları Sınavı’nın (YKS) üçüncü oturumu. 80 sorunun her birinde beş seçenek var.

### Hangi oturumlara girmelisiniz?

YKS-DİL puanınızın hesaplanabilmesi için **TYT ve YDT’ye girmeniz gerekiyor. AYT zorunlu değil.** Bu iki oturumda da aşağıdaki [asgari ham puan koşullarını](https://dokuman.osym.gov.tr/pdfdokuman/2026/YKS/basvuru_kilavuz06022026.pdf#page=51) sağlamalısınız.

- TYT’de Türkçe **veya** Temel Matematik testlerinden en az birinde 0,5 ya da daha yüksek ham puan.
- YDT’de en az 0,5 ham puan.

Her testte dört yanlış bir doğruyu götürür. Örneğin YDT’de 60 doğru ve 12 yanlışınız varsa **60 − 12/4 = 57 net** yaparsınız.

### Diploma notu kaç puan getirir?

**DİL sınav puanı** hesaplanırken TYT’nin ağırlığı %40, YDT’nin %60 ([Tablo 1E](https://dokuman.osym.gov.tr/pdfdokuman/2026/YKS/basvuru_kilavuz06022026.pdf#page=52)). Bu ağırlıklar standart puanlara uygulanıyor. Dolayısıyla 57 neti 0,60 ile çarpıp YDT’nin kaç puan getireceğini bulamazsınız.

**Yerleştirme puanı (Y-DİL)** için sınav puanınıza Ortaöğretim Başarı Puanınızın (OBP) katkısı eklenir. **OBP = diploma notu × 5**. Diploma notu 50’nin altındaysa veya bildirilmemişse hesapta 50 kullanılır. OBP 250 ile 500 arasındadır. Normalde **0,12 × OBP** kadar, en fazla 60 puan alırsınız.

Diploma notunuz 80 ise OBP’niz 400, katkısı **48 puan**.

2025’te ÖSYM sizi bir programa merkezî olarak yerleştirdiyse kayıt yaptırmasanız bile 2026’da OBP katsayınız kural olarak yarıya düşer.

Katsayı yarıya düştüğünde 80 diploma notunun katkısı 48 yerine **24 puan** olur. Mezuniyetle ilgili istisnalar için [2026 YKS Kılavuzu’ndaki OBP bölümüne](https://dokuman.osym.gov.tr/pdfdokuman/2026/YKS/basvuru_kilavuz06022026.pdf#page=37) bakın.

**Başarı sıranız** diğer adaylar arasında kaçıncı olduğunuzu gösterir. Özellikle öğretmenlik programlarında aranan başarı sırası koşuluna tercih yapacağınız yılın [ÖSYM kılavuzundan](https://www.osym.gov.tr/TR,8832/yks-yuksekogretim-kurumlari-sinavi.html) bakın.

### Dilden hangi bölümleri tercih edebilirsiniz?

DİL puanıyla tercih edebileceğiniz bölümler arasında İngilizce Öğretmenliği, İngiliz Dili ve Edebiyatı, Mütercim ve Tercümanlık, Dilbilimi ve Turizm Rehberliği var.

YDT’ye hangi dilden girerseniz girin DİL başarı sıralaması ortak. Ancak her bölüm her sınav dilini kabul etmiyor. Aynı bölümün koşulları üniversiteye göre de değişebiliyor.

[YÖK Atlas’ta](https://yokatlas.yok.gov.tr/) ilgilendiğiniz programı açıp **Koşullar** bölümüne bakın. Örneğin “Yabancı dil sınavına İngilizceden girmek zorunludur.” şartı varsa YDT’ye başka bir dilden girerek o programa yerleşemezsiniz. Tercih yapacağınız yılın ÖSYM kılavuzunda programın yanındaki özel koşul numaralarını da kontrol edin.

## Veriler, yöntem ve kaynaklar

Aralık 2026 itibarıyla 2018–2026 arasında yapılan **9 İngilizce YDT’yi (720 soru)** ve **19 İngilizce YDS’yi (1.520 soru)** inceledim. Her hesapta bu sınavların tamamı yok. Kelime tekrarları için 2022–2026 YDT’lerinin ilk dört sorusunu, çeldiriciler için 2024–2026 YDT’lerinin sekiz bölümünü aldım.

[10 sekmeli Excel çalışma kitabı](ydt-analiz-2018-2026.xlsx), [veri sözlüğü](data/README.md) ve aşağıdaki 20 CSV dosyasının tamamı ücretsizdir.

| İncelemek istediğiniz konu | CSV dosyaları |
| --- | --- |
| Soru türleri ve sıralama | [Sınav yapısı](data/sinav_yapisi.csv), [Bölümlerin iç yapıları](data/bolum_ic_yapilari.csv) |
| Kitapçık uzunluğu | [Yıllık kelime sayıları](data/yillik_kelime_sayilari.csv), [18 bölümün kelime payları](data/bolum_kelime_paylari.csv) |
| Bölüm başına metin | [Ortak metin, soru kökü ve seçenekler](data/bolum_metin_yapisi.csv), [45 okuma parçası](data/okuma_parcalari_45.csv) |
| Kelime | [Kullanım sıklığı](data/kelime_sikligi.csv), [Eski sınavlarda tekrar](data/kelime_tekrarlari.csv), [Benzer sıklıktaki seçenekler](data/kelime_eslestirme.csv) |
| Dil bilgisi | [Cloze boşlukları](data/cloze_bosluk_turleri.csv), [Bağlaçlar](data/dil_bilgisi_baglac.csv), [Edatlar](data/dil_bilgisi_edat.csv) |
| Yanlış seçenekler | [Sekiz bölümün özeti](data/celdirici_ozet_2024_2026.csv), [Etiketlerin yıllık dağılımı](data/celdirici_dagilimi_2024_2026.csv), [Okuma çeldiricileri](data/okuma_celdirici_2024_2026.csv) |
| Kelime benzerliği ve tahmin kuralları | [Çeviri benzerliği ve okuma kestirmeleri](data/ceviri_ve_kisayollar.csv), [Paragraf tutarlılığı](data/paragraf_tutarliligi.csv) |
| YDT ve YDS | [Okuma karşılaştırması](data/ydt_yds_karsilastirma.csv), [Oturumlara göre sayımlar](data/okuma_oturumlari.csv), [Ortalama hesabı](data/README.md#okuma-ortalamalarını-nasıl-kontrol-edebilirsiniz), [Eşit kelime bütçesi](data/ydt_yds_esit_butce.csv) |

### Kelimeleri nasıl saydım?

Ortak parçaları bir kez, seçeneklerin her birini ayrı ayrı saydım. Çeviride yalnızca İngilizce kelimeleri hesaba kattım.

<details>
<summary>İki sayım yöntemi ve dönem karşılaştırması</summary>

Ana sayımda metni Unicode NFKC biçimine dönüştürüp harf dizilerini saydım. Kelime içindeki kesme işaretlerini ve kısa çizgileri korudum. Aynı kelime on kez geçiyorsa toplama on kez girdi.

Yönergeleri ve cümle numaralarını dışarıda bıraktım. Çeviride 64–69’da soru kökleri, 70–75’te seçenekler hesaba girdi. Bir bölümde o türden İngilizce metin yoksa tabloda ilgili hücreyi boş bıraktım.

**Neden bir yerde 131,7, başka bir yerde 131,8 yazıyor?** YDT–YDS okuma karşılaştırmasında ve 1.300 kelimelik liste denemesinde ASCII sayımını kullandım. Bu sayım yalnızca A–Z ve a–z harflerini tanıyor. Unicode bunların dışındaki harfleri de tanıdığı için bir kelimenin nerede bitip diğerinin nerede başladığı değişebiliyor.

| Sayılan İngilizce metin | Unicode | ASCII |
| --- | ---: | ---: |
| 9 YDT kitapçığının tamamı | 70.468 | 70.499 |
| YDT’de okuma sorusu başına ortalama | 131,7 | 131,8 |
| 2022–2026 YDT okuma parçaları | 4.575 | 4.583 |

İki sayım arasındaki farkı yıl yıl gösterdim. ([Veri](data/yillik_kelime_sayilari.csv)) YDT ve YDS’yi karşılaştırırken bir yılda birden fazla YDS yapıldıysa önce o yılın oturumlarının ortalamasını aldım. Sonra dokuz yıla eşit ağırlık verdim.

**Yılları başka bir yerden ayırsak artışın çoğu yine seçeneklerden mi gelirdi?** Evet. Sınavları tarih sırasına dizip iki tarafta da en az üç kitapçık kalacak şekilde 2020, 2021, 2022 ve 2023’ün ardından ayrı ayrı böldüm. Seçeneklerin toplam artıştaki payı **%60,5–%66,5** arasında kaldı.

Dönem ortalamalarını birbirinden çıkardıktan sonra sonucu yuvarladım. Bu yüzden tabloda gördüğünüz yuvarlanmış sayılarla hesap yaparsanız son basamak değişebilir.

</details>

<details>
<summary>Okuma sorularında seçenek uzunluğu ve ortak kelimeler</summary>

2018–2026 İngilizce YDT’lerinin okuma bölümünde her yıl 15 soru üzerinden üç seçim kuralını karşılaştırdım.

Yıllık sonuçları karşılaştırmak için doğru tahmine bir puan verdim. En uzun iki seçenek eşitse ve biri doğruysa yarım puan, üçü eşitse ve biri doğruysa üçte bir puan yazdım. Diğer kurallarda da eşitlikleri aynı şekilde paylaştırdım. Buradaki puanlar sınav neti değil. ([Veri](data/ceviri_ve_kisayollar.csv))

| Seçim kuralı | 15 soruda yıllık ortalama puan |
| --- | ---: |
| En uzun seçenek | 3,63 |
| En kısa seçenek | 2,01 |
| Parçayla en fazla ortak kelimesi olan seçenek | 2,81 |
| Beş seçenekten rastgele birini seçmenin beklenen puanı | 3,00 |

En yüksek puan 2019’da çıktı (7/15). En uzun seçeneğin puanı dokuz yılın beşinde 3’ün üstünde, birinde tam 3, üçünde 3’ün altındaydı. Son üç yılın 45 sorusunda toplam 3 + 1,5 + 4,5 = **9 puan**.

</details>

### Resmî kaynaklar

- [2018–2026 İngilizce YDT kitapçıkları ve cevap anahtarları](#yıllara-göre-ydt-kitapçıkları)

- [ÖSYM YKS sayfası](https://www.osym.gov.tr/TR,8832/yks-yuksekogretim-kurumlari-sinavi.html): Başvuru, sınav, puan hesabı ve tercih koşulları için ilgili yılın kılavuzları.
- [YÖK Atlas](https://yokatlas.yok.gov.tr/): Lisans programları, kontenjanlar ve geçmiş yılların yerleştirme bilgileri.

### Araştırmalar

Kitapçıklarla ilgili sayılar kendi ölçümlerim. Aşağıdaki çalışmalar yanlış seçeneklerin öğrenmeye etkisi, öğrendiklerimizi yeni sorularda nasıl kullandığımız ve soru zorluğu üzerine.

- Butler, A. C., & Roediger, H. L. (2008). [*Feedback enhances the positive effects and reduces the negative effects of multiple-choice testing.*](https://pubmed.ncbi.nlm.nih.gov/18491500/)
- Pan, S. C., & Rickard, T. C. (2018). [*Transfer of test-enhanced learning: Meta-analytic review and synthesis.*](https://pubmed.ncbi.nlm.nih.gov/29733621/)
- Freedle, R., & Kostin, I. (1993). [*The Prediction of TOEFL Reading Comprehension Item Difficulty for Expository Prose Passages for Three Item Types: Main Idea, Inference, and Supporting Idea Items*](https://eric.ed.gov/?id=ED385581). ETS, ERIC ED385581.
- Rupp, A. A., Garcia, P., & Jamieson, J. (2001). [*Combining Multiple Regression and CART To Understand Difficulty in Second Language Reading and Listening Comprehension Test Items*](https://eric.ed.gov/?id=EJ656670). *International Journal of Testing*, ERIC EJ656670.
- Gelen, İ., & Çakır, K. (2025). [*An Examination of the Compatibility of the English Language Teaching Program Outcomes in Türkiye with the Foreign Language Test (YDT) in Terms of Various Variables*](https://dergipark.org.tr/tr/download/article-file/5114393#page=14). *Journal of Language Research (JLR)*, 9(2). DOI: `10.51726/jlr.1756382`. (14. sayfadaki tablo, 2020–2023 sınavları ile ders kitaplarının karşılaştırılmasındaki kategorileri gösteriyor.)

### Bir hata mı gördünüz?

Bir soruyu farklı yorumladıysanız [buradan yazabilirsiniz](https://github.com/Kayra0Z/ydt-analiz/issues). Sınav yılını, soru numarasını ve hangi noktada ayrıldığımızı belirtmeniz yeterli. Bir tabloda hata bulduysanız dosyanın adını ve ilgili satırı da ekleyin.

### Lisans ve atıf

Verileri ve tabloları **CC BY 4.0** lisansıyla paylaşıyorum. Kaynak göstererek ve varsa yaptığınız değişiklikleri belirterek kullanabilirsiniz. Dosyalarda ÖSYM’ye ait soru metinleri, okuma parçaları veya cevap anahtarları yer almıyor.

> Kayra Yılmaz (2026). İngilizce YDT Rehberi ve Soru Analizi (2018–2026). EnglishAFL. https://github.com/Kayra0Z/ydt-analiz (CC BY 4.0).

## İşinize yarayabilecek linkler

[YDT’ye nasıl çalışılır?](https://englishafl.site/sayfalar/ydt-nasil-calisilir/) yazısında neden kitap okumaya bu kadar önem verdiğimi ve denemelerdeki yanlışlarınızdan nasıl yararlanabileceğinizi anlattım.

### Denemeden sonra

- [YDT ve YDS kelime listeleri](https://englishafl.site/sayfalar/ydt-kelime-listesi/) — Eksiklerinizi görmek için 1.300 kelimelik listeye göz atabilirsiniz. Aynı sayfada 3.239 kelimelik Extended liste de var. İkisinde de her anlam için ayrı bir örnek cümle bulacaksınız.
- [Phrasal verb listesi](https://englishafl.site/sayfalar/ydt-phrasal-verb-listesi/) — 160 phrasal verb’ün tek kelimelik İngilizce karşılıklarını ve Türkçe anlamlarını bir arada görebilirsiniz.
- [Preposition listesi](https://englishafl.site/sayfalar/ydt-preposition-listesi/) — Hangi isim, sıfat ve fiilin hangi edatla kullanıldığını örnek cümlelerle inceleyebilirsiniz.
- [Bağlaçlar listesi](https://englishafl.site/sayfalar/ydt-baglaclar-listesi/) — Bağlaçları anlamlarına göre grupladım. Örneğin zıtlık bildiren bağlaçların hepsini bir arada görebilirsiniz.

### İngilizce okumak ve dinlemek için

- [İngilizce okuma listem](https://englishafl.site/sayfalar/ingilizce-okuma-listesi/) — Kitapları ve kısa metinleri A1’den C2’ye kadar seviyelerine göre ayırdım. Ücretsiz okuyabileceklerinizin bağlantılarını da ekledim.
- [EnglishAFL Sözlük](https://sozluk.englishafl.site/) — Kitabınızı açıp okurken bilmediğiniz kelimelerin üzerine dokunarak anlamlarına bakabilir, daha sonra tekrar etmek istediklerinizi kaydedebilirsiniz.
- [İngilizce kaynakları listem](https://englishafl.site/sayfalar/ingilizce-kaynaklari/) — Makale okuyabileceğiniz siteleri, kitap arşivlerini, podcast’leri ve İngilizce çalışırken kullanabileceğiniz araçları burada topladım.
