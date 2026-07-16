import flet as ft

def main(page: ft.Page):
    page.title = "peems.org | Code Vault Starter"
    page.bgcolor = "#0B0C10"
    page.padding = 30
    page.scroll = ft.ScrollMode.AUTO

    header = ft.Container(
        content=ft.Row(
            controls=[
                ft.Icon(icon=ft.Icons.SECURITY, color="#14EFEF", size=45),
                ft.Column(
                    controls=[
                        ft.Text("Code Vault Console", size=20, weight="bold", color="white"),
                        ft.Text("Simulate local version control & branch commits before lauching into the cloud!", size=12, color="#969E9E"),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                )
            ]
        ),
        padding=ft.Padding.all(20),
        border_radius=15,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT, 
            end=ft.Alignment.CENTER_RIGHT,
            colors=["#2A2C2C", "#14EFEF"],
        ),
        border=ft.Border.all(1, "#A1E3E3")
    )

    staged_list = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Row([
                                ft.Icon(icon=ft.Icons.FOLDER_OUTLINED, color="#14EFEF", size=20),
                                ft.Text("Staged Changes", size=15, weight="bold", color="white"),
                            ], spacing=8),
                        ft.Container(
                            content=ft.Text("git status", size=10, color="#14EFEF", weight="bold"),
                            padding=ft.Padding.all(10),
                            border=ft.Border.all(1, "#A1E3E3"),
                            border_radius=12,
                        )
                    ],
                    # alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=10, color="#192020", expand=True),

                ft.Container(
                    content=ft.Row([
                        ft.Row([
                            ft.Icon(icon=ft.Icons.FILE_COPY, color="#14EFEF", size=15),
                            ft.Text("01. Code Vault.md", size=13, weight="bold", color="white"),
                        ], spacing=8),
                        ft.IconButton(
                            icon=ft.Icons.REMOVE_CIRCLE_OUTLINE,
                            icon_color="red",
                            icon_size=15,
                        )
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    bgcolor="#2C3232",
                    padding=ft.Padding.all(20),
                    border_radius=6,
                    width=200,
                    height=50,
                ),

                ft.Container(
                    content=ft.Row([
                        ft.Row([
                            ft.Icon(icon=ft.Icons.FILE_COPY,  color="#14EFEF", size=15),
                            ft.Text("secure_auth.py", size=13, weight="bold", color="white"),
                        ])
                    ])
                )
            
            ], 
        ),
        bgcolor="#2630302C",
        padding=12,
        border_radius=10,
        border=ft.Border.all(1, "#14EFEF"),
        width=350
    )

    # page.add(
    #     ft.Text("🛡️ Code Vault: Git Timeline", size=24, weight="bold", color="white"),
    #     ft.Text("A visual simulator of our repository history.", color="#8D8D8D"),
    #     ft.Divider(height=20, color="#1F2833"),
    #     ft.Column(
    #         controls=[
    #             ft.Text("✨ Commit #1: Initial Commit (Hello World setup)", size=16, color="#66FCF1"),
    #             ft.Text("Files: main.py, assets/logo.png", size=12, color="#8D8D8D"),
                
    #             ft.Divider(height=10, color="transparent"),
                
    #             ft.Text("🎨 Commit #2: Enhanced Layout & ID Card", size=16, color="#66FCF1"),
    #             ft.Text("Files: main.py, style.css", size=12, color="#8D8D8D"),
    #         ],
    #         spacing=15,
    #     )
    # )

    # page.add(
    #     ft.FloatingActionButton(
    #         icon=ft.Icons.ADD_TASK,
    #         bgcolor="#66FCF1",
    #         foreground_color="#0B0C10",
    #         tooltip="Git Commit - Create a new history node!",
    #         on_click=add_custom_commit,
    #     )
    # )

    page.add(
        header,
        staged_list,
    )

ft.run(main)