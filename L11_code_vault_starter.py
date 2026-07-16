import flet as ft

def main(page: ft.Page):
    page.title = "peems.org | Code Vault Starter"
    page.bgcolor = "#0B0C10"
    page.padding = 30

    page.add(
        ft.Text("🛡️ Code Vault: Git Timeline", size=24, weight="bold", color="white"),
        ft.Text("A visual simulator of our repository history.", color="#8D8D8D"),
        ft.Divider(height=20, color="#1F2833"),
        ft.Column(
            controls=[
                ft.Text("✨ Commit #1: Initial Commit (Hello World setup)", size=16, color="#66FCF1"),
                ft.Text("Files: main.py, assets/logo.png", size=12, color="#8D8D8D"),
                
                ft.Divider(height=10, color="transparent"),
                
                ft.Text("🎨 Commit #2: Enhanced Layout & ID Card", size=16, color="#66FCF1"),
                ft.Text("Files: main.py, style.css", size=12, color="#8D8D8D"),
            ],
            spacing=15,
        )
    )

    page.add(
        ft.FloatingActionButton(
            icon=ft.Icons.ADD_TASK,
            bgcolor="#66FCF1",
            foreground_color="#0B0C10",
            tooltip="Git Commit - Create a new history node!",
            on_click=add_custom_commit,
        )
    )

ft.run(main)