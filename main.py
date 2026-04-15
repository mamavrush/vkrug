import flet as ft
from time import sleep

def main(page: ft.Page):
    page.title = "В Круг"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#050505"
    page.padding = 20
    page.window_width = 420
    page.window_height = 780

    # Данные приложения
    if not hasattr(page, 'data') or page.data is None:
        page.data = {
            "real_estate": [
                {"id": 1, "title": "2-к квартира в центре", "price": 45000, "desc": "Светлая, свежий ремонт, 5 мин от метро", "type": "Аренда", "area": "58 м²"},
                {"id": 2, "title": "Студия 28 м²", "price": 32000, "desc": "Новый дом, 10 этаж, всё включено", "type": "Аренда", "area": "28 м²"},
                {"id": 3, "title": "3-к квартира у парка", "price": 8900000, "desc": "Продажа. Хорошее состояние", "type": "Продажа", "area": "82 м²"},
                {"id": 4, "title": "1-к квартира на окраине", "price": 25000, "desc": "Чистая, тихий район", "type": "Аренда", "area": "38 м²"},
            ],
            "electronics": [
                {"id": 5, "title": "iPhone 13 Pro 128GB", "price": 45000, "desc": "Отличное состояние, полный комплект", "type": "Продажа"},
                {"id": 6, "title": "Ноутбук Lenovo Legion 5", "price": 85000, "desc": "RTX 3060, 16GB RAM", "type": "Продажа"},
                {"id": 7, "title": "AirPods Pro 2", "price": 12500, "desc": "В отличном состоянии", "type": "Продажа"},
            ]
        }

    # ==================== ЭКРАН ЗАГРУЗКИ ====================
    def show_loading():
        page.clean()
        loading = ft.Column(
            [
                ft.Container(height=140),
                ft.Text("В Круг", size=52, weight=ft.FontWeight.BOLD, color="#00ff9d"),
                ft.Text("Круг своих сделок", size=17, color="#777777"),
                ft.Container(height=80),
                ft.ProgressRing(width=92, height=92, stroke_width=8, color="#00ff9d"),
                ft.Container(height=40),
                ft.Text("Загрузка приложения...", size=15, color="#555555")
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True
        )
        page.add(loading)
        page.update()
        sleep(2.6)
        show_main_menu()

    # ==================== ГЛАВНОЕ МЕНЮ ====================
    def show_main_menu():
        page.clean()

        def glass_card(icon, title, subtitle, on_click):
            return ft.GestureDetector(
                content=ft.Container(
                    width=168,
                    height=160,
                    bgcolor=ft.Colors.with_opacity(0.26, "#ffffff"),
                    border_radius=22,
                    border=ft.border.all(2, ft.Colors.with_opacity(0.48, "#ffffff")),
                    shadow=ft.BoxShadow(blur_radius=25, color=ft.Colors.with_opacity(0.4, "#00ff9d")),
                    padding=16,
                    content=ft.Column([
                        ft.Icon(icon, size=38, color="#00ff9d"),
                        ft.Text(title, size=17.5, weight=ft.FontWeight.BOLD),
                        ft.Text(subtitle, size=12.8, color="#bbbbbb", text_align=ft.TextAlign.CENTER),
                    ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8)
                ),
                on_tap=on_click
            )

        cards_row = ft.Row(
            [
                glass_card(ft.Icons.HOME, "Недвижимость", "Аренда и продажа", lambda e: show_real_estate()),
                glass_card(ft.Icons.PHONE_ANDROID, "Электроника", "Гаджеты и техника", lambda e: show_electronics()),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20
        )

        create_btn = ft.FilledButton(
            "Создать объявление",
            width=320,
            height=58,
            style=ft.ButtonStyle(bgcolor="#00ff9d", color="#000000"),
            on_click=lambda e: show_create_page()
        )

        main_content = ft.Column(
            [
                ft.Container(height=40),
                ft.Text("В Круг", size=42, weight=ft.FontWeight.BOLD, color="#00ff9d"),
                ft.Text("Круг своих сделок", size=17, color="#aaaaaa"),
                ft.Container(height=50),
                cards_row,
                ft.Container(height=70),
                create_btn
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True
        )

        page.add(main_content)
        page.update()

    # ==================== СТРАНИЦА НЕДВИЖИМОСТИ С РАБОЧИМИ ФИЛЬТРАМИ ====================
    def show_real_estate():
        page.clean()

        page.appbar = ft.AppBar(
            title=ft.Text("Недвижимость"),
            bgcolor="#1a1a1a",
            leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: show_main_menu())
        )

        # Сохраняем состояние фильтров
        if not hasattr(page, 'real_estate_filters'):
            page.real_estate_filters = {"type": "Все", "price_from": "", "price_to": ""}

        type_filter = ft.Dropdown(
            label="Тип",
            options=[
                ft.dropdown.Option("Все"),
                ft.dropdown.Option("Аренда"),
                ft.dropdown.Option("Продажа")
            ],
            value=page.real_estate_filters["type"],
            width=130
        )

        price_from = ft.TextField(
            label="Цена от",
            value=page.real_estate_filters["price_from"],
            width=85,
            height=45,
            keyboard_type=ft.KeyboardType.NUMBER
        )

        price_to = ft.TextField(
            label="Цена до",
            value=page.real_estate_filters["price_to"],
            width=85,
            height=45,
            keyboard_type=ft.KeyboardType.NUMBER
        )

        def apply_filters(e):
            page.real_estate_filters["type"] = type_filter.value
            page.real_estate_filters["price_from"] = price_from.value
            page.real_estate_filters["price_to"] = price_to.value
            show_real_estate()  # перезагружаем с новыми фильтрами

        filter_row = ft.Row([
            type_filter,
            price_from,
            price_to,
            ft.ElevatedButton("Применить", on_click=apply_filters, height=45)
        ], spacing=8, alignment=ft.MainAxisAlignment.CENTER)

        list_view = ft.ListView(spacing=12, padding=10, expand=True)

        filtered = page.data["real_estate"]

        # Применяем фильтры
        if type_filter.value and type_filter.value != "Все":
            filtered = [ad for ad in filtered if ad["type"] == type_filter.value]

        if price_from.value and price_from.value.isdigit():
            filtered = [ad for ad in filtered if ad["price"] >= int(price_from.value)]

        if price_to.value and price_to.value.isdigit():
            filtered = [ad for ad in filtered if ad["price"] <= int(price_to.value)]

        for ad in filtered:
            card = ft.GestureDetector(
                content=ft.Card(
                    content=ft.Container(
                        padding=15,
                        content=ft.Column([
                            ft.Text(ad["title"], size=17, weight=ft.FontWeight.BOLD),
                            ft.Text(ad["desc"], size=14, color="#aaaaaa"),
                            ft.Row([
                                ft.Text(f"{ad['price']} ₽", size=19, color="#00ff9d", weight=ft.FontWeight.BOLD),
                                ft.Text(ad["type"], size=13, color="#00cc77" if ad["type"] == "Аренда" else "#ff8800"),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            ft.Text(f"{ad.get('area', '')}", size=13, color="#888888")
                        ])
                    )
                ),
                on_tap=lambda e, ad=ad: show_detail(ad)
            )
            list_view.controls.append(card)

        if not list_view.controls:
            list_view.controls.append(ft.Text("По заданным фильтрам ничего не найдено", size=16, color="#666666"))

        page.add(ft.Column([filter_row, list_view], expand=True, spacing=15))
        page.update()

    # ==================== СТРАНИЦА ЭЛЕКТРОНИКИ ====================
    def show_electronics():
        page.clean()

        page.appbar = ft.AppBar(
            title=ft.Text("Электроника"),
            bgcolor="#1a1a1a",
            leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: show_main_menu())
        )

        list_view = ft.ListView(spacing=12, padding=10, expand=True)

        for ad in page.data["electronics"]:
            card = ft.GestureDetector(
                content=ft.Card(
                    content=ft.Container(
                        padding=15,
                        content=ft.Column([
                            ft.Text(ad["title"], size=17, weight=ft.FontWeight.BOLD),
                            ft.Text(ad["desc"], size=14, color="#aaaaaa"),
                            ft.Row([
                                ft.Text(f"{ad['price']} ₽", size=19, color="#00ff9d", weight=ft.FontWeight.BOLD),
                                ft.Text(ad["type"], size=13, color="#ff8800"),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ])
                    )
                ),
                on_tap=lambda e, ad=ad: show_detail(ad)
            )
            list_view.controls.append(card)

        if not list_view.controls:
            list_view.controls.append(ft.Text("Пока нет объявлений", size=16, color="#666666"))

        page.add(list_view)
        page.update()

    # ==================== ДЕТАЛЬНАЯ КАРТОЧКА ====================
    def show_detail(ad):
        page.clean()

        page.appbar = ft.AppBar(
            title=ft.Text(ad["title"]),
            bgcolor="#1a1a1a",
            leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: show_main_menu())
        )

        def start_deal(e):
            show_deal_simulation(ad)

        content = ft.Column(
            [
                ft.Text(ad["title"], size=22, weight=ft.FontWeight.BOLD),
                ft.Text(f"{ad['price']} ₽", size=28, color="#00ff9d", weight=ft.FontWeight.BOLD),
                ft.Text(ad["desc"], size=15, color="#cccccc"),
                ft.Container(height=40),
                ft.FilledButton(
                    "Начать сделку через крипту",
                    width=320,
                    height=60,
                    style=ft.ButtonStyle(bgcolor="#00ff9d", color="#000000"),
                    on_click=start_deal
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            expand=True
        )

        page.add(content)
        page.update()

    # ==================== СИМУЛЯЦИЯ СДЕЛКИ ====================
    def show_deal_simulation(ad):
        page.clean()

        page.appbar = ft.AppBar(
            title=ft.Text("Симуляция сделки"),
            bgcolor="#1a1a1a",
            leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: show_detail(ad))
        )

        status = ft.Text("Ожидание подтверждения...", size=16, color="#ffaa00")

        simulation_content = ft.Column(
            [
                ft.Text("Сделка через крипту (USDT)", size=20, weight=ft.FontWeight.BOLD, color="#00ff9d"),
                ft.Text(f"Сумма: {ad['price']} ₽ (~{round(ad['price']/92, 2)} USDT)", size=18),
                ft.Container(height=20),
                ft.Text("Адрес кошелька продавца:", size=14, color="#aaaaaa"),
                ft.Text("0x742d35Cc6634C0532925a3b844Bc454e4438f44e", size=13, color="#888888", selectable=True),
                ft.Container(height=30),
                status,
                ft.Container(height=40),
                ft.FilledButton(
                    "Подтвердить перевод USDT",
                    width=320,
                    height=60,
                    style=ft.ButtonStyle(bgcolor="#00ff9d", color="#000000"),
                    on_click=lambda e: complete_deal(status)
                ),
                ft.TextButton("Отменить сделку", on_click=lambda e: show_detail(ad))
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
            expand=True
        )

        page.add(simulation_content)
        page.update()

    def complete_deal(status_text):
        status_text.value = "Сделка успешно завершена! ✅"
        status_text.color = "#00ff9d"
        page.update()
        sleep(2)
        show_main_menu()

    # ==================== СОЗДАНИЕ ОБЪЯВЛЕНИЯ ====================
    def show_create_page():
        page.clean()

        page.appbar = ft.AppBar(
            title=ft.Text("Создать объявление"),
            bgcolor="#1a1a1a",
            leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: show_main_menu())
        )

        image_preview = ft.Image(
            src="https://picsum.photos/id/1015/300/200",
            width=280,
            height=180,
            border_radius=12,
            visible=False
        )

        def pick_image(e):
            image_preview.src = "https://picsum.photos/id/1015/300/200"
            image_preview.visible = True
            page.update()

        pick_image_btn = ft.ElevatedButton("Загрузить фото", on_click=pick_image)

        category = ft.Dropdown(
            label="Категория",
            options=[ft.dropdown.Option("Недвижимость"), ft.dropdown.Option("Электроника")],
            width=300
        )

        title = ft.TextField(label="Название объявления", width=300)
        price = ft.TextField(label="Цена (руб)", width=300, keyboard_type=ft.KeyboardType.NUMBER)
        desc = ft.TextField(label="Описание", multiline=True, min_lines=3, width=300)
        deal_type = ft.Dropdown(
            label="Тип сделки",
            options=[ft.dropdown.Option("Аренда"), ft.dropdown.Option("Продажа")],
            width=300
        )

        def save_ad(e):
            if not title.value or not price.value or not category.value:
                snack = ft.SnackBar(content=ft.Text("Заполните название, цену и категорию", color="white"), bgcolor="#1f1f1f")
                page.overlay.append(snack)
                snack.open = True
                page.update()
                return

            new_ad = {
                "id": len(page.data["real_estate"] + page.data["electronics"]) + 1,
                "title": title.value,
                "price": int(price.value),
                "desc": desc.value or "Нет описания",
                "type": deal_type.value or "Продажа",
                "category": "real_estate" if category.value == "Недвижимость" else "electronics"
            }

            if category.value == "Недвижимость":
                page.data["real_estate"].append(new_ad)
            else:
                page.data["electronics"].append(new_ad)

            snack = ft.SnackBar(content=ft.Text("Объявление успешно опубликовано!", color="white"), bgcolor="#1f1f1f")
            page.overlay.append(snack)
            snack.open = True
            page.update()

            show_main_menu()

        save_btn = ft.FilledButton("Опубликовать объявление", on_click=save_ad, width=300, height=55)

        form = ft.Column([
            category,
            title,
            price,
            deal_type,
            desc,
            pick_image_btn,
            image_preview,
            ft.Container(height=20),
            save_btn
        ], spacing=15, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

        page.add(form)
        page.update()

    # Запуск
    show_loading()


if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.FLET_APP)