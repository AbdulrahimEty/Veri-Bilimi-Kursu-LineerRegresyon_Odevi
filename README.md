🚗 Car Price Prediction - Veri Bilimi Projesi
Selamlar! Bu proje, Atıl Samancıoğlu'nun Udemy'deki Veri Bilimi kursu kapsamında, 
araç özelliklerinden fiyat tahmini yapabilen bir regresyon modeli geliştirmek amacıyla hazırlanmıştır. 
Sadece kod yazmakla kalmayıp, verinin içindeki "gürültüyü" temizlemeye odaklandığım bir çalışma oldu.

🧐 Neler Yaptım? (İşin Mutfağı)
Veri seti ilk geldiğinde oldukça karışıktı, ben de şu adımları izleyerek düzenledim:

Marka Stratejisi (Feature Engineering): Araba isimleri (CarName) çok spesifik modeller içeriyordu. 
Bu modelleri tek tek modele öğretmek yerine, ilk kelimeleri çekerek sadece marka (brand) bilgilerini aldım.

"Diğerleri" Grubu: Bazı markalar veri setinde sadece 1-2 kere geçiyordu. 
Modelin bu nadir markaları ezberlemesini (overfitting) istemediğim için, 5'ten az kaydı olan markaları "other" kategorisinde topladım.

Temizlik: Tahmin gücü olmayan car_ID gibi gereksiz kolonları doğrudan eledim.

Sayısal Dönüşüm (Encoding): Kategorik verileri (yakıt türü, vites, marka vb.) bilgisayarın anlayacağı dile, yani 0 ve 1'lere (One-Hot Encoding) çevirdim.

Hizalama (Scaling): Beygir gücü ile motor hacmi farklı ölçeklerde olduğu için StandardScaler kullanarak her şeyi aynı teraziye getirdim.

🛠️ Kullanılan Teknolojiler
Pandas & NumPy: Veri manipülasyonu ve analizi.

Scikit-Learn: Model kurma, ölçeklendirme ve performans ölçümü.

Linear Regression: Fiyat tahmini için kullandığım ana algoritma.

📊 Model Performansı
Modelin başarısını ölçmek için şu metriklere odaklandım:

R2 Score: Modelin fiyatlardaki değişkenliği ne kadar iyi açıkladığı.

MAE (Mean Absolute Error): Tahminlerimin gerçek fiyattan ortalama kaç dolar saptığı.

MSE: Hataların karesel ortalaması (büyük hataları daha net görmek için).