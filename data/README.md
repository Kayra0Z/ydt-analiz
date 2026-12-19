# Veri Dosyaları Sözlüğü (`data/`)

Bu klasör, **İngilizce YDT Analizi (2018–2026)** çalışmasının 18 toplu sayısal tablosunu makinece okunabilir UTF-8 CSV biçiminde sunar. Aynı tabloların biçimlendirilmiş 10 sekmeli Excel sürümü üst klasördeki `ydt-analiz-2018-2026.xlsx` çalışma kitabındadır.

> **Telif ve gizlilik notu:** Bu klasörde ÖSYM soru metni, okuma parçası alıntısı veya cevap anahtarı bulunmaz. Tüm dosyalar yalnızca toplu sayısal ölçümlerden ve bu çalışma için yazılmış özgün Türkçe konu başlıklarından oluşur.

## Ortak sayım kuralları

- **NFKC Unicode sayımı:** YDT kitapçık uzunlukları, bölümlerin uzunlukları, Cloze uzunlukları ve 45 okuma parçası dizini `[^\W\d_]+(?:['’-][^\W\d_]+)*` düzenli ifadesiyle NFKC normalizasyonu sonrası sayılmıştır. Ortak parçalar bir kez, çevirilerin yalnız İngilizce tarafı (EN→TR kök, TR→EN seçenekler) alınmış; yönergeler ve Romen rakamları (I–V) çıkarılmıştır.
- **Yapısal olarak bulunmayan bileşenler:** `bolum_metin_yapisi.csv` dosyasında yapısal olarak o bölümde yer almayan bileşenler (ör. EN→TR çeviride İngilizce seçenekler, TR→EN çeviride İngilizce kökler, anlam bozan cümlede Romen rakamlı seçenekler, Cloze testinde ayrı soru kökleri) `0` değil boş hücre (`""`) ile gösterilir.
- **ASCII karşılaştırması:** YDT–YDS okuma karşılaştırması ve 1.300 kelimelik tarihsel simülasyon orijinal ASCII sayımını (`[A-Za-z]+(?:['’-][A-Za-z]+)*`) kullanır. Dokuz yıllık YDT toplamında Unicode–ASCII farkı `-31` kelimedir (`yillik_kelime_sayilari.csv` içinde her iki sütun birlikte verilir).
- **Ortak anahtarlar ve ondalık ayracı:** Bölümler arası eşleştirme için `bolum_kodu` (18 alt bölüm) ve `grup_kodu` (11 geniş grup) kullanılır. CSV dosyalarında ondalık ayracı nokta (`.`) olarak yazılır; oranlar pay ve payda sütunlarıyla ayrı saklanır.

## Dosya listesi (20 CSV) ve tablo kimlikleri (`T01`–`T12`)

| Tablo | Dosya | Satır | İçerik ve temel sütunlar |
| :---: | :--- | ---: | :--- |
| T01 | `sinav_yapisi.csv` | 18 | 1–80 YDT bölüm sırası, soru sayısı (`ydt_soru`), pay (`ydt_pay_pct`) ve YDS karşılığı (`yds_soru`). 9 YDT ve 19 YDS kitapçığının tamamında sabit. |
| T02 | `bolum_metin_yapisi.csv` | 11 | 11 geniş YDT bölümünün 9 yıllık ve soru başına İngilizce kelime sayıları (`soru_basi_ortak`, `soru_basi_kok`, `soru_basi_secenek`, `soru_basi_toplam`, `soru_basi_ortanca`, `secenek_yayilim_ortanca`, `yapi_notu`). |
| T03 | `cloze_bosluk_turleri.csv` | 10 | 2018–2026 yıllık Cloze testi parça/seçenek kelime sayıları ve 5 boşluklu sabit yapı (`fiil_yapisi`, `edat`, `edat_obegi`, `baglac`, `kelime`, `phrasal_verb`) + toplam satırı. |
| T04 | `celdirici_ozet_2024_2026.csv` | 8 | 2024–2026 YDT’lerinde model kodlamalı 8 bölümün önde gelen çeldirici etiketi, seçenek pay/paydası (`secenek_n`, `secenek_toplam`), etkilenen soru ve ikinci geçiş uyumu (`uyum_n`, `uyum_toplam`). |
| T04 | `celdirici_dagilimi_2024_2026.csv` | 40 | 2024–2026 YDT’lerinde 8 bölümdeki 660 yanlış seçeneğin tüm birincil model etiketleri, yıllık dağılımları (`yil_2024`–`yil_2026`) ve uyum sayıları. |
| T05 | `yillik_kelime_sayilari.csv` | 9 | 2018–2026 yıllık İngilizce kelime sayıları (`okuma_parcalari`, `okuma_secenekleri`, `tum_secenekler`, `soru_kokleri`, `cloze`, `toplam_unicode`, `toplam_ascii`, `fark_unicode_eksi_ascii`). |
| T05 | `bolum_kelime_paylari.csv` | 18 | 18 sınav alt bölümünün 9 yıllık NFKC Unicode toplamı (`toplam_9y`), yıllık ortalaması (`yillik_ort`), kitapçık payı (`kitapcik_pay_pct`), dönem ortalamaları ve min–maks aralığı. |
| T06 | `okuma_parcalari_45.csv` | 45 | 2018–2026 arasındaki 45 okuma parçası için özgün Türkçe konu başlığı, `parca_kelime`, `uc_kok_kelime`, `onbes_secenek_kelime`, `toplam_set_kelime` ve `secenek_parcadan_uzun` (0/1). |
| T07 | `kelime_eslestirme.csv` | 10 | Önceki dört YDT’de tekrarlar ve aynı soruda sıklığı yakın iki seçeneğin karşılaştırması. Yıl başına iki eşik. |
| T07 | `kelime_sikligi.csv` | 9 | YDT’de ilk dört sorunun doğru cevapları için genel İngilizce kullanım sıklığı ve aynı sorudaki seçeneklerle karşılaştırma. |
| T07 | `kelime_tekrarlari.csv` | 6 | 2022–2026 yılları ve toplam satırı için önceki YDT’lerde (2018–önceki yıl) Q1–4 birebir yazım tekrarları (`secenek_*`, `dogru_*`) ve 1.300 kelimelik otomatik tarihsel simülasyon (`sim1300_*`, ASCII). |
| T08 | `dil_bilgisi_baglac.csv` | 7 | 9 YDT ve 19 YDS’deki doğrulanmış 150 bağlaç sorusunun doğru cevap anlam kategorileri (`ydt_cloze_disi`, `ydt_cloze`, `yds_cloze_disi`, `yds_cloze`, `toplam_150`). |
| T08 | `dil_bilgisi_edat.csv` | 3 | 9 YDT (45 boşluk) ve 19 YDS’deki (114 boşluk) edat boşluk türleri ile 2022–2026 YDT’de önceki takvim yıllarının YDT ve YDS’leriyle eşleşen kullanım sayıları (`ydt_2022_2026_bosluk`, `ydt_2022_2026_onceki_tekrar`). |
| T09 | `ceviri_ve_kisayollar.csv` | 9 | 2018–2026 çeviri seçenek çiftleri ortalama Jaccard benzerliği (`en_tr_jaccard_pct`, `tr_en_jaccard_pct` ve tekrarlı biçimler) ile okuma sorularındaki yüzeysel tahmin kuralları (eşitlik paylaştırmalı puan, /15). |
| T09 | `paragraf_tutarliligi.csv` | 8 | Anlam bütünlüğünü bozan cümle (Q76–80) sorularında kök ve birebir biçim tabanlı komşu örtüşmesi ölçütleri (`tekil_secim`, `tekil_isabet`, `paylastirmali_puan`, `konum_korumali_beklenti`). |
| — | `okuma_celdirici_2024_2026.csv` | 6 | 2024–2026 YDT’lerindeki 45 okuma sorusu (180 yanlış seçenek) için model kodlamalı çeldirici alt tablosu (`celdirici_dagilimi_2024_2026.csv` okuma alt kümesiyle uyumlu). |
| T10 | `okuma_oturumlari.csv` | 28 | Her kitapçık için parça ve soru grubu sayıları, kelime toplamları ve kitapçıktan yeniden sayılan sorular. |
| T10 | `ydt_yds_karsilastirma.csv` | 9 | 2018–2026 YDT ve YDS okuma metrikleri: parça uzunluğu, tam blok, soru başına blok (YDT 3, YDS 4 soru) ve NAWL 1.2 akademik kelime yüzdesi (ASCII, önce oturumlara sonra yıllara eşit ağırlık verildi. Her iki hesapta da 45 YDT ve 95 YDS parçası kullanıldı). |
| T11 | `ydt_yds_esit_butce.csv` | 5 | 2022–2026 Q1–4 100 seçeneği için yıl başına eşit kelime bütçesinde (hipergeometrik, yerine koymadan) önceki YDT ve YDS’den beklenen eşleşmeler. |
| T12 | `bolum_ic_yapilari.csv` | 15 | Bölüm içi sabit yapılar ve çift sütun sayımları: Q1–4 sözcük türü sırası (9/9), çift boşluklu fiil/edat sütun benzersizliği, ikili bağlaç 2. sütun tekrarı, boşluk/replik konumları, okuma seti uzunluk kıyaslaması ve Q76–80 paragraf uç değerleri (`ydt_deger`, `ydt_payda`, `yds_deger`, `yds_payda`, `birim`). |

### Kelime sıklığı

[Wordfreq 3.1.1](https://github.com/rspeer/wordfreq) İngilizce verisinde seçeneklerin küçük harfe çevrilmiş yazımını aradım. Çekimli biçimleri birleştirmedim. Aynı yazımın farklı anlamları birlikte sayılıyor. Her soru ayrı sayıldı. Sıklıklar genel İngilizce için tahmindir. Öğrencilerin soruları ne ölçüde doğru yanıtladığını göstermez.

Doğru cevapları milyon kelimede 1’den az, 1’den 10’a kadar (10 hariç) ve 10 veya üzeri olarak ayırdım (Zipf sınırları 3 ve 4). Ardından her doğru cevabı yalnızca kendi sorusundaki diğer dört seçenekle karşılaştırdım. Dördünden de yüksekse `en_sik`, dördünden de düşükse `en_seyrek`, diğer durumlarda `arada` sütununa ekledim. Bir seçeneği sözlükte bulunmayan üç soruyu yalnızca bu ikinci hesaptan çıkardım (`eksik_verili_soru`).

### Benzer sıklıktaki seçenekler

2022–2026 İngilizce YDT’lerinin ilk dört sorusunda her doğru cevabı aynı sorunun genel İngilizcede kullanım sıklığı en yakın yanlış seçeneğiyle eşleştirdim. Wordfreq’te bulunmayan yanlış seçenekleri adaylar arasından çıkardım. Eşit uzaklıkta iki aday olursa alfabetik sırada ilkini alacak şekilde hesapladım. Seçim sırasında geçmiş sınavlara bakmadım.

Her yıl yalnızca önceki dört İngilizce YDT’nin tamamında, aynı yazımla arama yaptım. Örneğin 2026 için 2022–2025’i kullandım. `eski_sinavda_secenek` ve `eski_sinavda_dogru` o yılın 20 seçeneği ve 4 doğru cevabı içinde bulunanları gösterir. Bu iki sayı aynı yılın iki satırında tekrarlanır. **Toplarken tek eşik seçin.**

`zipf_fark_ust_sinir_yuzde_bir` sütunundaki 30, en fazla 0,30 Zipf farkı (yaklaşık iki kat) demek. Bu sınırı aşan altı soruyu çift hesabından çıkardım. 14 çiftin 6’sında yalnız doğru, 4’ünde yalnız yanlış, 1’inde iki seçenek de geçmişti. 3 çiftte ikisi de geçmemişti. Sınırı 0,15’e indirince kalan 9 çiftte aynı sırayla 4, 2, 0 ve 3 sonucunu aldım. Bu ikinci grup ilk grubun içinde. Eşleştirme kelimelerin anlamını veya öğrencilerin onları ne kadar iyi bildiğini ölçmüyor.

## Ek yöntem ayrıntıları

- **1.300 kelimelik tarihsel simülasyon (`kelime_tekrarlari.csv`):** Her hedef YDT (2022–2026) için yalnız önceki takvim yıllarına ait **YDT ve YDS** kitapçıkları (`13, 16, 19, 22, 26` sınav) kullanılır; hedef yılın hiçbir YDT veya YDS sınavı havuza girmez. İngilizce metinler `spaCy en_core_web_md` ile sözlük maddesine (lemma) indirgenir ve otomatik olarak CEFR-J 1.5, Octanove C1/C2, NAWL 1.2 ve genel İngilizce Zipf sıklığına göre `keep / review / drop` sepetlerine ayrılır. **Filtresiz** liste tüm sözcüklerden, **filtreli** liste `drop` sepeti (temel A1–A2, özel ad, tekil nadir jargon) çıkarıldıktan sonra kalan `keep + review` sepetinden önce göründüğü farklı sınav sayısı, ardından toplam geçiş sayısı ve alfabetik sıra ile ilk `1.300` sözlük maddesini seçer. Hedef YDT’de eşleşme, bu 1.300 maddenin geçmiş sınavlarda görülmüş çekimli biçimleri de dahil edilerek ASCII sayımla ölçülür (`4.583` okuma kelimesi; Unicode toplamı `4.575`, fark `8`). Ayrı `spaCy` sözlük maddesi (lemma) kontrolünde önceki YDT’lerde yalnız yanlış seçeneklerde görülenlerin tekrarı `20/100` seçenek ve `6/20` doğru cevaptır (yıllık `[3, 4, 4, 4, 5]` ve `[3, 1, 0, 2, 0]`).
- **Çeviri benzerliği (`ceviri_ve_kisayollar.csv`):** Her çeviri sorusundaki 5 seçeneğin oluşturduğu `10` çift arasında küçük harfe çevrilmiş (Türkçe seçeneklerde Türkçe büyük/küçük harf kuralıyla) sözcük kümelerinin ortalama Jaccard benzerliği (`|A ∩ B| / |A ∪ B|`); noktalama hariç, işlev sözcükleri dahil, çekimli biçimler ayrı sayılır. Tekrarlı sütunlar çoklu küme (multiset) Jaccard’ı kullanır.
- **Edatlar (`dil_bilgisi_edat.csv`).** Her kitapçıkta iki çift boşluklu soruya cloze testlerindeki tekli edat boşlukları eklenir. YDT’de 5, YDS’de 6 boşluk sayılır. Edat öbeği soruları kapsam dışındadır. Her hedef boşluk için önceki takvim yıllarının YDT ve YDS’lerinde aynı kullanım sınıfı ve aynı kalıp etiketi aranır. Etiketler anlam temelli grupta daha geniş bir ilişkiyi, kelimeye bağlı grupta belirli bir kelimeyle kullanımı gösterir. Eşleşme sayısı boşluk başına en fazla birdir.
- **Model kodlamalı çeldiriciler (`celdirici_ozet_2024_2026.csv`, `celdirici_dagilimi_2024_2026.csv`):** 2024–2026 YDT’lerinde 8 bölümdeki `165` sorunun `660` yanlış seçeneğine birincil model etiketi verilmiştir. İkinci geçiş uyumu, 8 bölümden seçilen `140` yanlış seçeneklik alt örneklemde iki modelin aynı ana etiketi verme oranıdır (`125/140 = %89,3`). Her bölümün `uyum_n` ve `uyum_toplam` değerleri o bölümde tekrar incelenen tüm etiketleri kapsar. Dağılım tablosunda bu değerler her etiket satırında tekrarlandığı için toplama yaparken yalnızca özet tablosunu kullanın. Öğrencilerin hangi seçeneği işaretlediğini bu verilerden çıkaramayız.
- **Eşit kelime bütçesi (`ydt_yds_esit_butce.csv`):** Aynı yazımdaki kelimeler karşılaştırılır (ASCII, küçük harf). Her hedef yıl için önceki her takvim yılından birer YDT ve YDS seçilip iki serideki en kısa uygun örneklemle sınırlı aynı yıllık kelime bütçesi (`7.103`, `3.119`, `3.564`, `818–866`, `20`) yerine koymadan çekilir; beklenen eşleşme hipergeometrik olasılıkla hesaplanır, yıl içindeki YDS oturumları eşit ağırlıkla ortalanır.
- **Paragraf tutarlılığı (`paragraf_tutarliligi.csv`):** Anlam bozan cümle (Q76–80) sorularında sık kullanılan işlev kelimeleri dışındaki alfabetik kelimelerle komşu cümleler arası Jaccard örtüşmesi ölçülür. `lemma` sözlük maddelerini, `surface` kelimelerin metindeki biçimlerini karşılaştırır. Köprü ölçütü sözlük maddeleriyle beklenen puanı geçerken (15,33 ve 12,54), aynı hesabı birebir yazımla yaptığımızda bu fark kaybolur (12,33 ve 12,46). `45` soruluk ölçütler tüm konumları (I–V), `39` soruluk ölçütler yalnız cevap anahtarının iç konumlarda (II–IV) olduğu soruları kapsar; `bridge` (köprü) bir cümle çıkarıldığında öncesiyle sonrası arasındaki örtüşmeyi, `gain` bu köprü ile cümlenin kendi komşu ortalaması arasındaki farkı ölçer.

## Yanlış seçenekler nasıl sınıflandırıldı?

[Özet tabloda](celdirici_ozet_2024_2026.csv) 2024–2026 YDT’lerinin 21–75. sorularını inceledim. Her soruda cevap anahtarındaki seçeneği ayırdım. Diğer dört seçenek için yapay zekâ, sorunun türüne göre aşağıdaki ölçütlerden birini ana gerekçe olarak seçti. Bir seçenek birden çok açıdan sorunlu olsa da [dağılım tablosunda](celdirici_dagilimi_2024_2026.csv) yalnızca ana etiketi saydım.

| Bölüm | Model hangi ayrımları yaptı? |
| --- | --- |
| Cümle tamamlama | Önce zamir veya zaman uyuşmazlığına, sonra aynı yargıdaki bağlaç ve anlam yönüne baktı. İkisi de yoksa kopukluğu konu veya anlam ilişkisine bağladı. |
| Okuma | Metinle çelişme, desteksiz bilgi ekleme, iki kişi ya da neden ile sonucu karıştırma, kapsamı değiştirme, kesinliği abartma ve yazarın tutumunu yanlış yorumlama. |
| Diyalog | Önceki söze cevap vermeme, önceki söze uyup sonrakiyle uyuşmama, yan konuya geçme ve konuşanın tutumunu tersine çevirme. |
| Anlamca en yakın cümle | Mantık bağı, miktar veya derece, olasılık veya niyet, özne veya olay sırası, bilgi ekleme veya çıkarma. |
| Duruma uygun ifade | İletişim amacını boşa çıkarma, yanlış üslup, durumun bir ayrıntısını yanlış anlama ve aşırı tepki. |
| Paragraf tamamlama | Sırasıyla geçiş ifadesi, sonraki cümlenin gönderme yaptığı kavram, önceki cümlenin kurduğu bağ ve yan konuya sapma. İlk uyan ölçüt seçildi. |
| Her iki çeviri yönü | Özne, çatı, yan cümle ilişkisi, niteleyicinin bağlandığı öge, kelime anlamı, kip, derece ve eksik ya da fazla bilgi. |

**İki model ne kadar sık aynı kararı verdi?** İlk çalışmada sorular bölüm ve sınava göre gruplandı. Örneklem seçiminde çeviri için yön, diğer bölümler için yıl da dikkate alındı. Seçilen 35 YDT sorusunu ikinci model, cevap anahtarını görerek ama ilk etiketleri görmeden sınıflandırdı. İki modelin ana etiketi 140 yanlış seçeneğin 125’inde aynıydı. Bir öğretmenin değerlendirmesiyle karşılaştırmadığımız için buradan doğruluk oranı çıkaramayız.

**Kılavuzdaki örnekler.** Kontrol için seçilen üç paragraf tamamlama sorusundan ikisi (2025’te 61, 2026’da 59) elimdeki kılavuzda da örnek olarak geçiyor. İkinci modelin bu örnekleri görüp görmediğini doğrulayamadım. İki sorunun sekiz yanlış seçeneğinde de modeller aynı etiketi verdi. Bunları çıkarınca 33 soruda 132 yanlış seçenek kalıyor. Modeller bunların 117’sinde aynı etiketi verdi (%88,6).

Çalışma kayıtlarında ikinci model `Flash`, cümle ve paragraf tamamlama bölümlerinin son sınıflandırmasında ilk model `Pro` adıyla geçiyor. Tüm bölümler için kesin model sürümlerini ve ilk komutların tam metnini doğrulayamadım. Yukarıdaki tablo, sınıflandırma kılavuzunun özeti.

### Diyaloglarda ikinci bir kontrol

Yukarıdaki 35 soruluk örneklemden ayrı olarak 2024, 2025 ve 2026 İngilizce YDT kitapçıklarında 44–48. soruların tamamını yeniden incelettim. Gemini Helium (XHigh) üç kitapçığı ve cevap anahtarlarını gördü. İlk etiketleri görmedi. Her yanlış seçenek için aynı dört gerekçeden birini seçmesini istedim. Birden fazlası uyuyorsa hangisine öncelik vereceğini belirtmedim.

| Ana gerekçe | İlk sınıflandırma | Helium |
| --- | ---: | ---: |
| Sonraki replikle uyuşmuyor | 31 | 24 |
| Önceki söze cevap vermiyor | 8 | 13 |
| Yan konuya geçiyor | 18 | 19 |
| Konuşanın tutumunu veya rolünü tersine çeviriyor | 3 | 4 |
| **Toplam** | **60** | **60** |

İki değerlendirme 60 seçeneğin 49’unda aynı sonuca vardı. Helium, 2024’te 47, 2025’te 46 ve 2026’da 48. soruda hiçbir seçeneğe “sonraki replikle uyuşmuyor” etiketini vermedi. [Özet tablodaki](celdirici_ozet_2024_2026.csv) 10/12 ise ilk çalışmada kontrol edilen üç diyaloga ait. Bu iki kontrolün sonuçlarını toplamadım.

## Okuma ortalamalarını nasıl kontrol edebilirsiniz?

[Oturum tablosunda](okuma_oturumlari.csv) her satır bir kitapçık. İlk sütun veri kümesindeki kitapçık kimliğidir. Kelimeler yıllık karşılaştırmayla aynı ASCII yöntemiyle sayıldı.

1. Parça uzunluğu için `parca_kelime` toplamını `parca_sayisi` değerine bölün. Bu hesaba beş parçanın tamamı giriyor.
2. Soru başına uzunluk için `tam_grup_kelime` toplamını önce `tam_grup_sayisi` değerine, sonra YDT’de 3’e, YDS’de 4’e bölün. Bir grup, parçayla birlikte ona bağlı tüm soru köklerini ve seçenekleri içerir.
3. Son sütun, metin aktarımında soru köküyle seçeneklerin veya iki sorunun birbirine karıştığı yerleri gösteriyor. Beş YDS kitapçığındaki bu on sorunun her birinde kökü ve beş seçeneği kitapçık üzerinden yeniden saydım. İki hesapta da tüm parçalar yer alıyor.
4. Aynı sınavın aynı yıldaki oturum ortalamalarına eşit ağırlık verin. Ardından dokuz yılın ortalamasını alın. Ara sonuçları yuvarlamayın.

**Bu beş kitapçığı çıkarırsak sonuç değişir mi?** Kalan 14 YDS kitapçığıyla her yılı yine temsil edebiliyoruz. Soru başına ortalama 126,0 kelimeden 124,7’ye iniyor. YDT ortalaması 131,8 kelime. Her iki hesapta da YDS yalnızca 2019 ve 2023’te öne geçiyor.

[Yıllık karşılaştırmada](ydt_yds_karsilastirma.csv) `ydt_nawl_pct` ve `yds_nawl_pct` sütunları yalnızca okuma parçalarına ait. Her parçada spaCy’nin harflerden oluşan kelimeler olarak ayırdığı birimleri saydım. Bunların yüzde kaçının NAWL 1.2’deki biçimlerle eşleştiğine baktım. Büyük ve küçük harf ayrımı yapmadım. Tekrarları her geçişte saydım. Önce parçaların yüzdelerini, ardından oturumları ve yılları kendi içlerinde eşit ağırlıkla ortaladım.

## Yıllara göre beklenen eşleşmeler

[T11 tablosunun](ydt_yds_esit_butce.csv) ilk satırında beş yılın toplamı var. Her yılın ilk dört kelime sorusundaki 20 seçeneği, önceki yılların kitapçıklarından eşit sayıda kelime alındığında kaç kez bulmayı bekleriz? Örneğin 2026 için 2018–2025 sınavlarını kullandım. Her geçmiş yıldan sınav başına 7.103 İngilizce kelime alındığını varsaydım.

| YDT yılı | Önceki YDT’lerde (20 üzerinden) | Önceki YDS’lerde (20 üzerinden) |
| --- | ---: | ---: |
| 2022 | 5,91 | 8,94 |
| 2023 | 11,86 | 13,30 |
| 2024 | 7,91 | 10,88 |
| 2025 | 8,83 | 12,27 |
| 2026 | 10,40 | 9,11 |

T11’de yıllık değerleri toplamadan önce yuvarlamadım.

## Kaynak ve lisans

Kayra Yılmaz ([EnglishAFL](https://englishafl.site)). Veri ve tablolar **CC BY 4.0** ile paylaşılmıştır; kaynak gösterilerek ve değişiklik yapıldıysa belirtilerek kullanılabilir.
