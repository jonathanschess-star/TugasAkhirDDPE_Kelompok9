import flet as ft

from menu import MENU, recommend


def main(page: ft.Page):
    page.title = "GitEat"
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE_700)
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.Colors.WHITE
    page.padding = 0

    #teks sebelum diinput harganya.
    budget_field = ft.TextField(
        label="Budget kamu",
        value="0",
        prefix=ft.Text("Rp "),
        keyboard_type=ft.KeyboardType.NUMBER,
        border=ft.OutlineInputBorder(border_radius=12),
        expand=True,
    )
    minimum_harga = ft.TextField(
        label="Harga Minimum",
        value="0",
        prefix=ft.Text("Rp "),
        keyboard_type=ft.KeyboardType.NUMBER,
        border=ft.OutlineInputBorder(border_radius=12),
        expand=True,
    )
    spice_dropdown = ft.Dropdown(
        label="Rasa",
        value="Bebas", 
        options=[
            ft.DropdownOption(text="Bebas"),
            ft.DropdownOption(text="Pedas"),
            ft.DropdownOption(text="Manis"),
            ft.DropdownOption(text="Biasa")
        ],
        border=ft.OutlineInputBorder(border_radius=12),
        expand=True,
    )

    results = ft.Column(spacing=10, controls=[
        ft.Container(
            padding=18,
            border_radius=16,
            bgcolor=ft.Colors.WHITE,
            content=ft.Row(
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.SCHEDULE, color=ft.Colors.BLUE_700, size=25),
                    ft.Column(tight=True, spacing=3, controls=[
                        ft.Text("Waktu istirahat terbatas?", weight=ft.FontWeight.BOLD),
                        ft.Text("Isi tiga pilihan, kami bantu pilihkan menu.", color=ft.Colors.GREY_700),
                    ]),
                ],
            ),
        )
    ])

    def format_price(amount: int) -> str:
        return f"Rp{amount:,}".replace(",", ".")

    def menu_card(item, index: int):
        if item.rasa == "Pedas":
            spice_label = "🌶 Pedas"
        elif item.rasa == "Manis":
            spice_label = "Manis"
        else:
            spice_label = "Biasa"
        return ft.Container(
            padding=12,
            border_radius=16,
            bgcolor=ft.Colors.WHITE,
            border=ft.Border.all(1, ft.Colors.BLUE_700),
            content=ft.Row(
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
                controls=[
                    ft.Image(src=item.image, width=128, height=92, fit=ft.BoxFit.COVER, border_radius=12),
                    ft.Column(expand=True, spacing=5, controls=[
                        ft.Text(f"{index}. {item.name}", size=17, weight=ft.FontWeight.BOLD),
                        ft.Text(item.description, size=13, color=ft.Colors.GREY_700),
                        ft.Row(spacing=10, controls=[
                            ft.Text(format_price(item.price), weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_800),
                            ft.Text(spice_label, size=12, color=ft.Colors.GREY_700),
                        ]),
                    ]),
                ],
            ),
        )

    def find_food():
        try:
            budget = int((budget_field.value or "").replace(".", "").replace(",", "").strip())
            if budget <= 0:
                raise ValueError
        except ValueError:
            results.controls = [ft.Text("Masukkan budget dalam angka yang lebih dari 0.", color=ft.Colors.ERROR)]
            page.update()
            return
        try:
            minimum = int((minimum_harga.value or "").replace(".", "").replace(",", "").strip())
            if minimum < 0:
                raise ValueError
        except ValueError:
            results.controls = [ft.Text("Masukkan Harga Minimum dalam angka yang lebih dari negatif.", color=ft.Colors.ERROR)]
            page.update()
            return
        recommendations, fallback = recommend(budget, spice_dropdown.value, minimum)
        if minimum > budget:
            results.controls = [
                ft.Container(
                    padding=18,
                    border_radius=16,
                    bgcolor=ft.Colors.ORANGE_50,
                    content=ft.Text(f"Minimum Harga Melebihi Budgetnya."),
                )
            ]
        elif not recommendations:
            cheapest = min(item.price for item in MENU)
            expensive = max(item.price for item in MENU)
            if cheapest > budget:
                results.controls = [
                    ft.Container(
                        padding=18,
                        border_radius=16,
                        bgcolor=ft.Colors.ORANGE_50,
                        content=ft.Text(f"Belum ada menu di budget ini. Menu termurah mulai {format_price(cheapest)}."),
                    )
                ]
            elif expensive < minimum:
                results.controls = [
                    ft.Container(
                        padding=18,
                        border_radius=16,
                        bgcolor=ft.Colors.ORANGE_50,
                        content=ft.Text(f"Belum ada menu dengan harga ini. Menu termahal yaitu {format_price(expensive)}."),
                    )
                ]    
            else:
                results.controls = [
                    ft.Container(
                        padding=18,
                        border_radius=16,
                        bgcolor=ft.Colors.ORANGE_50,
                        
                        content=ft.Text(f"Tidak Ada Menu dengan Kriteria Tersebut."),
                    )
                ]
                
        else:
            heading = "Pilihan yang cocok buat kamu" if not fallback else "Pilihan sesuai budget"
            description = (
                "Paling sesuai budget dan preferensimu."
                if not fallback
                else "Belum ada yang cocok dengan pilihan pedasmu, jadi ini opsi lain yang masih masuk budget."
            )
            results.controls = [
                ft.Text(heading, size=19, weight=ft.FontWeight.BOLD),
                ft.Text(description, color=ft.Colors.GREY_700),
                *(menu_card(item, index) for index, item in enumerate(recommendations, start=1)),
            ]
        page.update()

    content = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=18,
        controls=[
            ft.Container(
                #column makan apa hari ini yang hijau
                padding=ft.Padding.symmetric(horizontal=20, vertical=24),
                border_radius=22,
                bgcolor=ft.Colors.BLUE_700,
                content=ft.Column(spacing=8, controls=[
                    ft.Row(spacing=8, controls=[
                        
                        ft.Icon(ft.Icons.RESTAURANT_MENU, color=ft.Colors.WHITE, size=24),
                        ft.Text("GITEAT", color=ft.Colors.WHITE, size=20, weight=ft.FontWeight.BOLD),
                    ]),
                    ft.Row(spacing = 249, controls = [
                        ft.Text("Makan apa\nhari ini?", size=32, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                        ft.Image(src="LogoPacil.png", width =100, height = 100)]),
                ]),
            ),
            #Column cari makanan sesuai budget dan pedas.
            ft.Container(
                padding=20,
                border_radius=20,
                bgcolor=ft.Colors.WHITE,
                border=ft.Border.all(1, ft.Colors.BLUE_700),
                content=ft.Column(spacing=14, controls=[
                    ft.Text("Cari menu", size=20, weight=ft.FontWeight.BOLD),
                    budget_field,
                    minimum_harga,
                    spice_dropdown,
                    ft.Button(
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=8,
                            controls=[ft.Icon(ft.Icons.SEARCH), ft.Text("Pilihkan menu")],
                        ),
                        on_click=find_food,
                        bgcolor="#C2410C",
                        color=ft.Colors.WHITE,
                    ),
                ]),
            ),
            results,
            ft.Text("Menu dan harga bisa disesuaikan dengan kantinmu.", size=12, color=ft.Colors.GREY_600, text_align=ft.TextAlign.CENTER),
        ],
    )
    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                expand=True,
                alignment=ft.Alignment.TOP_CENTER,
                padding=ft.Padding.symmetric(horizontal=16, vertical=12),
                content=ft.Container(max_width=560, expand=True, content=content),
            ),
        )
    )

#Menjalankan APlikasi
ft.run(main)
