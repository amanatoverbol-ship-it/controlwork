import flet as ft
def main(page: ft.Page):
    page.title = 'Title of the page'
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    greeting_history=[]
    favorite_greetings = []

    greeting_text = ft.Text('History of greetings', size=20, color=ft.Colors.BLUE_900)
    favorite_greeting_text=ft.Text('Favourite users: ', size =20 , color=ft.Colors.GREEN_500)
    text_hello= ft.Text('Hello', color=ft.Colors.BLUE_900, size=48)
    def text_name(e):
        print(text_input.value)
        if text_input.value.strip() == '':
            text_hello.value ='You did not enter your name'
            text_hello.color = ft.Colors.RED
        else:
            text_hello.value = f"Welcome, {text_input.value}"
            text_hello.color = ft.Colors.GREEN
            greeting_history.append(text_input.value)
            if len(greeting_history)>5:
                greeting_history.pop(0)
            greeting_text.value = "History of greetings: \n " + " \n ".join(greeting_history)
        text_input.value = ""
        page.update()
    def toggle_theme(e):
        if page.theme_mode== ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode= ft.ThemeMode.LIGHT
        page.update()
    button_theme = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=toggle_theme)
    page.add(button_theme)
    
    text_input= ft.TextField(label='Enter your name', on_submit=text_name, expand = False)
    btn = ft.ElevatedButton('SEND', on_click=text_name)
    def clear_history(e):
        greeting_history.clear()
        greeting_text.value = "History of greetings: \n " + " \n ".join(greeting_history)
        page.update()
    def add_to_favorites(e):
        name = text_hello.value.replace("Welcome, ", "")
        if name in favorite_greetings:
            return
        favorite_greetings.append(name)
        favorite_greeting_text.value = "Favourite greetings: \n " + " \n ".join(favorite_greetings)
        page.update()

    favourite_button = ft.IconButton(icon=ft.Icons.STAR, icon_color=ft.Colors.RED, on_click= add_to_favorites )
    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click = clear_history) 


    main_obj= ft.Row(controls=[text_input, btn, clear_button, favourite_button], alignment = ft.MainAxisAlignment.CENTER)
    text_Row= ft.Row(controls =[text_hello], alignment = ft.MainAxisAlignment.CENTER)

    page.add(text_Row, main_obj, ft.Row(controls=[greeting_text, favorite_greeting_text], alignment=ft.MainAxisAlignment.CENTER))
ft.app(target=main, view=ft.AppView.WEB_BROWSER)