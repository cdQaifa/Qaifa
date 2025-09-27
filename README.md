# 🛡️ QAİFA: LİNUX PENTEST OTOMASYON KİTİ

## Tanım (Ne Yapıyoruz?)

Qaifa, siber güvenlik ve penetrasyon testi (pentest) süreçlerini kolaylaştırmak amacıyla Python ile geliştirilmiş, Linux tabanlı menü kontrollü bir araçtır.

Amacımız, bilgi toplama (Information Gathering), zafiyet analizi (Vulnerability Analysis) ve sömürü/post-sömürü (Exploitation) aşamalarında kullanılan 15 popüler açık kaynaklı aracı tek bir terminal arayüzünde birleştirmektir.

## 🚀 Kurulum ve Çalıştırma

Bu araç sadece Debian tabanlı Linux dağıtımlarında (Kali Linux, Ubuntu vb.) çalışmak üzere tasarlanmıştır.

1.  Depoyu Klonla:
    ```bash
    git clone [https://github.com/cdQaifa/Qaifa.git](https://github.com/cdQaifa/Qaifa.git)
    cd Qaifa
    ```

2.  Aracı Çalıştır:
    ```bash
    python3 Qaifa.py
    ```
    (Not: Uygulama ilk çalıştığında, menüden araç seçimi sırasında `sudo` yetkisi isteyebilir.)

## 🛠️ Araçlar ve Kategoriler (Toplam 15)

| ID | Kategori | Örnek Araçlar |
|:---|:---|:---|
| **1-5** | **Bilgi Toplama (Information Gathering)** | The Harvester, Nmap, Sublist3r, Recon-ng, Amass |
| **6-10**| **Zafiyet Analizi (Vulnerability Analysis)** | Wapiti, SQLMap, Nikto, GoBuster, Arachni |
| **11-15**| **Sömürü/Post-Sömürü (Exploitation)** | Metasploit, Hashcat, Hydra, BloodHound, Wireshark |

---

## 🚨 ÖNEMLİ YASAL UYARI VE ETİK KULLANIM

**Lütfen aşağıdaki şartları dikkatlice okuyun:**

**Qaifa**, tamamen **eğitim, araştırma ve yasal güvenlik testleri** (Pentest) amacıyla tasarlanmıştır ve kullanılmalıdır.

* **YASAL SINIRLAR:** Bu araçları kullanarak yapacağınız tüm eylemlerden **tamamen siz sorumlusunuzdur.** Bu araçları **İZİNSİZ** ve **HUKUKİ DAYANAĞI OLMAYAN** herhangi bir sisteme, ağa veya web uygulamasına karşı kullanmak **kesinlikle yasaktır ve suç teşkil eder.**
* **İzin Gerekliliği:** Qaifa'daki araçları yalnızca kendi sistemlerinizde veya açıkça ve yazılı olarak izin aldığınız sistemlerde (Bug Bounty programları veya sözleşmeli pentest görevleri gibi) kullanın.
* **SORUMLULUK REDDİ:** Proje geliştiricisi, bu kitin etik olmayan, yasadışı veya kötü niyetli kullanımı nedeniyle doğabilecek hiçbir sonuçtan sorumlu tutulamaz.

**Qaifa'yı kullanarak, bu yasal ve etik kullanım kurallarını kabul etmiş olursunuz.**

 -Coder by Qaifa
