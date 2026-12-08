from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    name: str
    price: int
    rasa: str
    description: str
    image: str


MENU = [

    #AYAM KPK & BEBEK SOMEONE SURABAYA
    MenuItem("Nasi Gila", 14000, "Pedas", "Nasi goreng campur sosis, bakso, dan sayuran.", "nasi_gila.jpeg"),
    MenuItem("Nasi Gila Plus", 16000, "Pedas", "Nasi gila lengkap dengan tambahan tahu dan tempe.", "mie_ayam.svg"),
    MenuItem("Nasi Gila Plus-Plus", 20000, "Pedas", "Nasi gila porsi komplet dengan tahu, tempe, dan telur.", "mie_ayam.svg"),
    MenuItem("Bawal Goreng", 18000, "Biasa", "Ikan bawal goreng gurih dan renyah.", "bawal_goreng.jpeg"),
    MenuItem("Bawal Goreng Rica", 18000, "Pedas", "Ikan bawal goreng dengan bumbu rica-rica pedas.", "bawal_goreng.jpeg"),
    MenuItem("Bawal Goreng Mentega", 18000, "Biasa", "Ikan bawal goreng dengan siraman saus mentega gurih.", "mie_ayam.svg"),
    MenuItem("Bawal Goreng Cabe Kering", 18000, "Pedas", "Ikan bawal goreng dengan taburan bumbu cabe kering pedas.", "mie_ayam.svg"),
    MenuItem("Dadar Kremesan", 12000, "Biasa", "Telur dadar gurih dengan taburan kremesan renyah.", "mie_ayam.svg"),
    MenuItem("Bandeng Presto", 16000, "Biasa", "Ikan bandeng presto duri lunak goreng.", "mujair_goreng.jpeg"),
    MenuItem("Ikan Mujair", 18000, "Biasa", "Ikan mujair goreng garing.", "mujair_goreng.jpeg"),
    MenuItem("Ayam Kremes", 20000, "Biasa", "Ayam goreng empuk dengan taburan kremesan renyah.", "ayam_kremes.jpeg"),
    MenuItem("Ayam Rica", 20000, "Pedas", "Ayam dengan bumbu rica-rica pedas khas.", "ayam_rica.jpeg"),
    MenuItem("Ayam Kalasan", 20000, "Biasa", "Ayam goreng kalasan bumbu manis gurih.", "ayam_penyet.jpeg"),
    MenuItem("Ayam Kalasan Penyet Kremes", 20000, "Pedas", "Ayam kalasan penyet dengan sambal dan kremesan.", "mie_ayam.svg"),
    MenuItem("Ayam Asam Manis", 20000, "Biasa", "Potongan ayam goreng dengan siraman saus asam manis.", "mie_ayam.svg"),
    MenuItem("Ayam Goreng Tepung", 25000, "Biasa", "Ayam goreng balut tepung renyah.", "mie_ayam.svg"),
    MenuItem("Ayam Bengis (Sambal Ijo)", 20000, "Pedas", "Ayam goreng dengan sambal hijau pedas.", "ayam_bengis.jpeg"),
    MenuItem("Ayam Cah Cabe Kering", 18000, "Pedas", "Tumis ayam dengan bumbu cabe kering pedas.", "mie_ayam.svg"),
    MenuItem("Ayam Lodho", 20000, "Pedas", "Ayam kuah santan gurih pedas khas Jawa Timur.", "mie_ayam.svg"),
    MenuItem("Ayam Penyet", 20000, "Pedas", "Ayam goreng penyet dengan sambal segar.", "ayam_penyet.jpeg"),
    MenuItem("Ayam Goreng Mentega", 20000, "Biasa", "Ayam goreng dengan bumbu saus mentega.", "mie_ayam.svg"),
    MenuItem("Bebek Goreng Kremes", 22000, "Biasa", "Bebek goreng empuk dengan taburan kremesan.", "bebek_goreng.jpeg"),
    MenuItem("Bebek Goreng Rica", 22000, "Pedas", "Bebek goreng dengan bumbu rica-rica pedas.", "ayam_rica.jpeg"),
    MenuItem("Bebek Goreng Raya", 22000, "Biasa", "Bebek goreng bumbu spesial.", "mie_ayam.svg"),
    MenuItem("Sapo Tahu Seafood", 22000, "Biasa", "Sapo tahu lembut dengan isian aneka seafood.", "mie_ayam.svg"),
    MenuItem("Brokoli Ayam Jamur", 22000, "Biasa", "Tumis brokoli segar dengan potongan ayam dan jamur.", "mie_ayam.svg"),

    # Sate Pacil
    MenuItem("10 Sate Ayam", 14000, "Biasa", "10 tusuk sate ayam empuk dengan bumbu kacang atau kecap.", "Sate1.jpeg"),
    MenuItem("10 Sate Kambing", 16000, "Biasa", "10 tusuk sate kambing gurih dengan bumbu kecap pedas.", "Sate2.jpeg"),
    MenuItem("8 Tusuk Sate Ayam + Nasi", 15000, "Biasa", "Paket 8 tusuk sate ayam lengkap dengan nasi hangat.", "Sate1.jpeg"),
    MenuItem("10 Tusuk Sate Ayam + Nasi", 16000, "Biasa", "Paket 10 tusuk sate ayam lengkap dengan nasi hangat.", "Sate1.jpeg"),
    MenuItem("8 Tusuk Sate Kambing + Nasi", 16000, "Biasa", "Paket 8 tusuk sate kambing lengkap dengan nasi hangat.", "Sate2.jpeg"),
    MenuItem("10 Tusuk Sate Kambing + Nasi", 18000, "Biasa", "Paket 10 tusuk sate kambing lengkap dengan nasi hangat.", "Sate2.jpeg"),
    MenuItem("5 Sate Ayam + 5 Sate Kambing + Nasi", 17000, "Biasa", "Kombinasi 5 tusuk sate ayam dan 5 tusuk sate kambing lengkap dengan nasi.", "SatePacil.jpeg"),
    MenuItem("1/2 Sop + 1/2 Sate Ayam + Nasi", 16000, "Biasa", "Paket lengkap sop hangat, setengah porsi sate ayam, dan nasi.", "mie_ayam.svg"),
    MenuItem("1/2 Sop + 1/2 Sate Kambing + Nasi", 18000, "Biasa", "Paket lengkap sop hangat, setengah porsi sate kambing, dan nasi.", "mie_ayam.svg"),
    MenuItem("Sop Ayam + Nasi", 15000, "Biasa", "Sop ayam kuah kaldu gurih hangat dengan nasi.", "SopPacil.jpeg"),

    # Break Point Drink
    MenuItem("Mango Yakult", 11000, "Manis", "Perpaduan segar jus mangga manis dengan Yakult.", "mie_ayam.svg"),
    MenuItem("Mango Jelly", 11000, "Manis", "Minuman mangga segar dengan potongan jelly kenyal.", "mie_ayam.svg"),
    MenuItem("Oreo Jelly", 11000, "Manis", "Minuman creamy dengan remahan Oreo dan jelly kenyal.", "mie_ayam.svg"),
    MenuItem("Es Kopi Susu GA", 10000, "Manis", "Es kopi susu gula aren yang creamy dan menyegarkan.", "mie_ayam.svg"),
    MenuItem("Mohito", 10000, "Manis", "Minuman soda segar dengan perpaduan rasa mint dan jeruk nipis.", "mie_ayam.svg"),
    MenuItem("Es Susu Matcha", 10000, "Manis", "Perpaduan susu segar dan bubuk matcha premium yang lembut.", "mie_ayam.svg"),
    MenuItem("Taro Milk", 10000, "Manis", "Minuman susu rasa talas (taro) yang manis dan creamy.", "mie_ayam.svg"),
    MenuItem("Alpukat Kocok", 11000, "Manis", "Alpukat kocok lembut dengan susu kental manis dan es serut.", "AlpukatKocok.jpeg"),
    MenuItem("Durian Kocok", 11000, "Manis", "Daging durian kocok lembut dengan kuah susu creamy.", "DurianKocok.jpeg"),
    MenuItem("Aneka Buah Potong", 5000, "Manis", "Potongan aneka buah segar siap santap.", "AnekaBuahPotong.jpeg"),
    MenuItem("Asinan Buah", 5000, "Pedas", "Potongan buah segar dengan kuah asinan asam, manis, dan pedas.", "AsinanBuah.jpeg"),
    MenuItem("Sop Buah", 10000, "Manis", "Potongan aneka buah segar dengan kuah susu manis dan sirup.", "SopBuah.jpeg"),
    MenuItem("Salad Buah", 10000, "Manis", "Potongan buah segar dengan saus mayones creamy dan taburan keju.", "mie_ayam.svg"),
    MenuItem("Es Kacang Merah", 10000, "Manis", "Kacang merah empuk dengan kuah manis dan es serut menyegarkan.", "EsKacangMerah.jpeg"),
    MenuItem("Boba Aneka Rasa", 8000, "Manis", "Minuman manis aneka rasa dengan topping boba kenyal.", "AnekaMinumanBoba.jpeg"),
    MenuItem("Capcin", 7000, "Manis", "Es cappuccino segar dengan potongan cincau kenyal.", "Capcin.jpeg"),
    MenuItem("Cendol", 7000, "Manis", "Es cendol tradisional dengan santan gurih dan gula merah.", "Cendol.jpeg"),
    MenuItem("Sop Durian", 17000, "Manis", "Daging durian lembut dengan kuah creamy (pilihan topping: kelapa+keju, stroberi, ketan, kacang merah, roti, cendol).", "SopDurian.jpeg"),

    # Minuman Counter 18
    MenuItem("Es Teh Manis", 5000, "Manis", "Es teh manis segar.", "es_teh_manis.jpeg"),
    MenuItem("Es Teh Lemon", 8000, "Manis", "Es teh segar dengan perasan lemon.", "es_teh_lemon.jpeg"),
    MenuItem("Es Teh Milo", 8000, "Manis", "Perpaduan es teh manis dan bubuk cokelat Milo.", "es_teh_milo.jpeg"),
    MenuItem("Es Jeruk", 8000, "Manis", "Es jeruk peras segar.", "es_jeruk.jpeg"),
    MenuItem("Es Teh Susu", 8000, "Manis", "Teh tarik manis dengan campuran susu creamy.", "es_teh_susu.jpeg"),
    MenuItem("Milkshake Cokelat", 10000, "Manis", "Milkshake cokelat creamy dan dingin.", "milkshake_cokelat.jpeg"),
    MenuItem("Milkshake Cappucino", 10000, "Manis", "Milkshake rasa kopi cappuccino creamy.", "milkshake_cappucino.jpeg"),
    MenuItem("Milkshake Stroberi", 10000, "Manis", "Milkshake rasa stroberi manis dan segar.", "milkshake_stroberi.jpeg"),
    MenuItem("Milkshake Teh Tarik", 10000, "Manis", "Milkshake rasa teh tarik lembut.", "milkshake_teh_tarik.jpeg"),
    MenuItem("Milkshake Milo", 10000, "Manis", "Milkshake cokelat Milo yang kental dan manis.", "milkshake_milo.jpeg"),
    MenuItem("Milkshake Jeruk", 10000, "Manis", "Milkshake rasa jeruk segar dan creamy.", "milkshake_jeruk.jpeg"),
    MenuItem("Jus Apel", 10000, "Manis", "Jus buah apel segar yang menyehatkan.", "jus_apel.jpeg"),
    MenuItem("Jus Alpukat", 10000, "Manis", "Jus alpukat lembut dan creamy.", "jus_alpukat.jpeg"),
    MenuItem("Jus Buah Naga", 10000, "Manis", "Jus buah naga merah segar.", "jus_buah_naga.jpeg"),
    MenuItem("Jus Jambu", 10000, "Manis", "Jus jambu biji merah manis dan kental.", "jus_jambu.jpeg"),
    MenuItem("Jus Jeruk", 10000, "Manis", "Jus buah jeruk segar kaya vitamin C.", "jus_jeruk.jpeg"),
    MenuItem("Jus Mangga", 10000, "Manis", "Jus mangga harum manis dan kental.", "jus_mangga.jpeg"),
    MenuItem("Jus Melon", 10000, "Manis", "Jus buah melon hijau segar.", "jus_melon.jpeg"),
    MenuItem("Jus Pisang", 10000, "Manis", "Jus pisang lembut dan mengenyangkan.", "jus_pisang.jpeg"),
    MenuItem("Jus Sirsak", 10000, "Manis", "Jus buah sirsak segar dengan rasa manis asam.", "jus_sirsak.jpeg"),
    MenuItem("Jus Stroberi", 10000, "Manis", "Jus stroberi segar dengan rasa manis asam menyegarkan.", "jus_stroberi.jpeg"),
    MenuItem("Jus Tomat", 10000, "Manis", "Jus tomat segar dan menyehatkan.", "jus_tomat.jpeg"),
    MenuItem("Jus Wortel", 10000, "Manis", "Jus wortel segar alami.", "jus_wortel.jpeg")

    # Menu sebelumnya

    # MenuItem("Nasi goreng kampung", 15000, "Pedas", "Nasi gurih, telur, dan sambal khas.", "SatePacil.jpeg"),
    # MenuItem("Mie ayam", 13000, "Biasa", "Mie kenyal dengan ayam berbumbu dan sayur.", "mie_ayam.svg"),
    # MenuItem("Soto ayam", 16000, "Biasa", "Kuah hangat, ayam suwir, dan nasi.", "soto_ayam.svg"),
    # MenuItem("Bakso urat", 14000, "Pedas", "Bakso kenyal dengan kuah dan sambal.", "bakso.svg"),
    # MenuItem("Ayam geprek", 18000, "Pedas", "Ayam renyah dengan sambal yang bisa diatur.", "ayam_geprek.svg"),
    # MenuItem("Gado-gado Enakk", 12000, "Biasa", "Sayuran segar dengan saus kacang.", "gado_gado.svg"),
    # MenuItem("Nasi ayam kecap", 17000, "Biasa", "Ayam kecap manis dengan nasi hangat.", "nasi_ayam.svg"),
    # MenuItem("Mie goreng pedas", 15000, "Pedas", "Mie goreng berbumbu dengan rasa pedas.", "mie_goreng.svg"),
    # MenuItem("Sate Pacil 10 Tusuk", 18000, "Biasa", "10 Tusuk Sate Kambing Pacil", "SatePacil.jpg"),
    # MenuItem("Jus Alpukat", 8000, "Manis", "Alpukat segar yang diblender lembut dengan rasa manis dan creamy.", "mie_ayam.svg"),
    # MenuItem("Es Cappucino Cincau", 7000, "Manis", "Perpaduan kopi cappuccino creamy dengan cincau kenyal dan menyegarkan.", "mie_ayam.svg"),
    # MenuItem("Buko Mangga", 15000, "Manis", "Potongan mangga segar dengan kuah creamy manis dan lembut.", "mie_ayam.svg"),
    # MenuItem("Es Kacang Merah", 11000, "Manis", "Kacang merah lembut dengan kuah manis dan es yang menyegarkan.", "mie_ayam.svg"),
    # MenuItem("Sop Buah", 17000, "Manis", "Potongan aneka buah segar dengan kuah manis dan creamy.", "mie_ayam.svg"),
    # MenuItem("Sop Duren", 17000, "Manis", "Daging durian lembut dengan kuah manis dan creamy.", "mie_ayam.svg"),
    # MenuItem("Es Teler", 17000, "Manis", "Campuran alpukat, kelapa muda, dan nangka dengan kuah manis creamy.", "mie_ayam.svg")   


]


def recommend(budget: int, preference: str, minimum: int) -> tuple[list[MenuItem], bool]:
    affordable = [item for item in MENU if item.price <= budget and item.price >= minimum]
    if preference == "Pedas":
        matched = [item for item in affordable if item.rasa == "Pedas"]
    elif preference == "Manis":
        matched = [item for item in affordable if item.rasa == "Manis"]
    elif preference == "Biasa":
        matched = [item for item in affordable if item.rasa == "Biasa"]
    else:
        matched = affordable

    fallback = not matched and bool(affordable) and preference != "Bebas"
    options = matched
    options.sort(key=lambda item: (item.price, item.name))
    return options[:], fallback
