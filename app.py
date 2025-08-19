import flet as ft

def main(page: ft.Page):
    # Configurações da página
    page.title = "Hello World App"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.window_width = 400
    page.window_height = 300
    page.window_resizable = False
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # Texto principal
    hello_text = ft.Text(
        "Hello, Dundun!",
        size=48,
        weight=ft.FontWeight.BOLD,
        color=ft.colors.BLUE_600,
        text_align=ft.TextAlign.CENTER
    )
    
    # Subtítulo
    subtitle = ft.Text(
        "Bem-vindo ao meu primeiro app Flet!",
        size=18,
        color=ft.colors.GREY_700,
        text_align=ft.TextAlign.CENTER
    )
    
    # Botão interativo
    counter = 0
    counter_text = ft.Text(f"Cliques: {counter}", size=16, color=ft.colors.GREEN_600)
    
    def button_clicked(e):
        nonlocal counter
        counter += 1
        counter_text.value = f"Cliques: {counter}"
        page.update()
    
    button = ft.ElevatedButton(
        "Clique aqui!",
        on_click=button_clicked,
        style=ft.ButtonStyle(
            color=ft.colors.WHITE,
            bgcolor=ft.colors.BLUE_500,
            padding=20,
        )
    )
    
    # Container principal
    main_container = ft.Container(
        content=ft.Column(
            controls=[
                hello_text,
                ft.Divider(height=20, color=ft.colors.TRANSPARENT),
                subtitle,
                ft.Divider(height=30, color=ft.colors.TRANSPARENT),
                button,
                ft.Divider(height=20, color=ft.colors.TRANSPARENT),
                counter_text,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
        padding=30,
        border_radius=20,
        bgcolor=ft.colors.WHITE,
        border=ft.border.all(2, ft.colors.BLUE_200),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=15,
            color=ft.colors.BLUE_100,
            offset=ft.Offset(0, 5),
        )
    )
    
    # Adiciona o container à página
    page.add(main_container)

if __name__ == "__main__":
    ft.app(target=main)
