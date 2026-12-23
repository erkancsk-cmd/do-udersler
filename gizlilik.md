# Ders Süresi Ölçer: Gizlilik Politikası

Son güncelleme: 23 Aralık 2026

Ders Süresi Ölçer, yalnızca mebi.eba.gov.tr adresinde çalışan bir tarayıcı uzantısıdır. Bakanlıkla ya da MEBİ ile bir bağı yoktur.

## Neleri kaydeder?

- Açılan sayfanın ders, ünite ve konu adı
- Sayfada geçirilen süre ve günü
- Ders videosunun izlenen bölümleri, oynatma hızı ve video arka planda oynarken geçen süre

Ad, kullanıcı adı, parola, sınav sonucu, tuş vuruşları ve başka sitelerdeki gezinme bilgisi kaydedilmez.

## Kayıtlar nerede durur?

Kayıtlar tarayıcının kendi deposunda, bu bilgisayarda durur. Uzantının geliştiricisine gönderilmez.

## Şifreli yedek (isteğe bağlı)

Kullanıcı isterse kendi GitHub deposuna yedek alabilir. Bu özellik kapalı gelir. Kullanıcı bağlantı kodunu ve kendi GitHub erişim anahtarını girerse kayıtlar bu bilgisayarda AES-256 ile şifrelenir ve kullanıcının seçtiği depoya yazılır. Erişim anahtarı ve bağlantı kodu tarayıcının deposunda saklanır; anahtar yalnızca api.github.com adresine gönderilir.

## Paylaşım

Veriler satılmaz, reklam için kullanılmaz ve yukarıdaki yedek dışında üçüncü kişilerle paylaşılmaz.

## Silme

Uzantı kaldırılınca bilgisayardaki bütün kayıtlar silinir. GitHub yedeği, kullanıcının kendi deposundan silinebilir.

## İletişim

Sorular için bu deponun "Issues" bölümü kullanılabilir.
