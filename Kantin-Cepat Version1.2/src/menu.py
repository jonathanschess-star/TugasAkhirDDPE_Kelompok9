from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    name: str
    price: int
    rasa: str
    description: str
    image: str


MENU = [
    MenuItem("Nasi goreng kampung", 15000, "Pedas", "Nasi gurih, telur, dan sambal khas.", "SatePacil.jpeg"),
    MenuItem("Mie ayam", 13000, "Biasa", "Mie kenyal dengan ayam berbumbu dan sayur.", "mie_ayam.svg"),
    MenuItem("Soto ayam", 16000, "Biasa", "Kuah hangat, ayam suwir, dan nasi.", "soto_ayam.svg"),
    MenuItem("Bakso urat", 14000, "Pedas", "Bakso kenyal dengan kuah dan sambal.", "bakso.svg"),
    MenuItem("Ayam geprek", 18000, "Pedas", "Ayam renyah dengan sambal yang bisa diatur.", "ayam_geprek.svg"),
    MenuItem("Gado-gado Enakk", 12000, "Biasa", "Sayuran segar dengan saus kacang.", "gado_gado.svg"),
    MenuItem("Nasi ayam kecap", 17000, "Biasa", "Ayam kecap manis dengan nasi hangat.", "nasi_ayam.svg"),
    MenuItem("Mie goreng pedas", 15000, "Pedas", "Mie goreng berbumbu dengan rasa pedas.", "mie_goreng.svg"),
    MenuItem("Sate Pacil 10 Tusuk", 18000, "Biasa", "10 Tusuk Sate Kambing Pacil", "SatePacil.jpg"),
    MenuItem("Jus Alpukat", 8000, "Manis", "Minuman Segar", "mie_ayam.svg")
]


def recommend(budget: int, preference: str) -> tuple[list[MenuItem], bool]:
    affordable = [item for item in MENU if item.price <= budget]
    if preference == "Pedas":
        matched = [item for item in affordable if item.rasa == "Pedas"]
    elif preference == "Manis":
        matched = [item for item in affordable if item.rasa == "Manis"]
    elif preference == "Biasa":
        matched = [item for item in affordable if item.rasa == "Biasa"]
    else:
        matched = affordable

    fallback = not matched and bool(affordable) and preference != "Bebas"
    options = matched if matched else affordable
    options.sort(key=lambda item: (item.price, item.name))
    return options[:], fallback
