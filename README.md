# İstemci–Sunucu ile Toplama Uygulaması

**Ad Soyad:** İlayda KALENDER  
**Öğrenci No:** 220446040

## Proje Hakkında
Bu proje, Python'un standart `socket` kütüphanesi kullanılarak geliştirilmiş basit bir TCP client–server uygulamasıdır. Sunucu tek thread olarak çalışır, aynı anda yalnızca bir istemciye hizmet verir. İstemciden alınan iki sayının toplama işlemi sunucu tarafında yapılır ve sonuç istemciye geri gönderilir.

## Nasıl Çalıştırılır?
İki ayrı terminal açın ve proje klasöründe şu komutları sırasıyla çalıştırın:

1. İlk terminalde server başlatın:
   ```bash
   python server.py
   ```
2. İkinci terminalde client başlatın:
    ```bash
    python client.py
    ```
3. Client ekranında istenen birinci ve ikinci sayıyı girin. Sunucu toplamı hesaplayıp sonucu clienta gönderir ve bağlantılar kapanır.

  ## SORULAR VE CEVAPLAR

1. **bind:**
Server soketini belirli bir IP adresi ve port numarasına(127.0.0.1:5000) bağlar; yani server'ın hangi adreste hizmet vereceğini tanımlar.
   **listen:**
Soketi dinleme moduna alır ve dışarıdan gelecek bağlantı isteklerini kabul etmeye hazır hale getirir.
   **accept:**
Gelen bağlantı isteğini kabul edene kadar programı bekletir.Bir client bağlandığında, o client'a özel olarak haberleşmek için yeni bir soket nesnesi(connection) ve client'ın IP/port bilgisini(client_address) döndürür.
2. Client server çalışmıyorken bağlanmaya çalışırsa ne olur?

Sunucu kapalıyken python client.py çalıştırıldığında, belirtilen portta dinleyen bir server bulunamadığı için bağlantı işletim sistemi tarafından reddedilir ve client şu hatayı verip sonlanır:
ConnectionRefusedError: [WinError 10061] Hedef makine etkin olarak reddettiğinden bağlantı kurulamadı

3. Sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa ne olur?

Sunucu tek thread çalıştığı için aynı anda yalnızca bir istemciyle iletişim kurabilir. İlk istemci bağlıyken ikinci bir istemci python client.py çalıştırdığında ekranda "Sunucuya bağlanıldı." yazar ancak sunucudan karşılama mesajı gelmeden sırada bekler. İlk istemcinin toplama işlemi bitip sunucu kapandığında ise ikinci istemci şu hatayı alarak sonlanır:
ConnectionResetError: [WinError 10054] Varolan bir bağlantı uzaktaki bir ana bilgisayar tarafından zorla kapatıldı