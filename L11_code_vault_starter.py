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
            colors=["#12191B", "#388282"],
        ),
        border=ft.Border.all(1, "#14EFEF")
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
                            content=ft.Text("git status", size=11, color="#1D1F1F", weight="bold"),
                            padding=ft.Padding(12, 4, 12, 4),
                            border=ft.Border.all(1, "#32CCDE"),
                            border_radius=15,
                            bgcolor="#14EFEF",
                        )
                    ], spacing=60,
                ),
                ft.Divider(height=15, color="#192020", expand=True),

                ft.Container(
                    content=ft.Row([
                        ft.Row([
                            ft.Icon(icon=ft.Icons.FILE_COPY, color="#14EFEF", size=15),
                            ft.Text("01. Code Vault.md", size=13, weight="bold", color="white"),
                        ], spacing=10),
                        ft.IconButton(
                            icon=ft.Icons.REMOVE_CIRCLE_OUTLINE,
                            icon_color="red",
                            icon_size=15,
                        )
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    bgcolor="#2C3232",
                    padding=ft.Padding(15, 10, 15, 10),
                    border_radius=8,
                    border=ft.Border.all(1, "#232D38")
                ),

                ft.Container(
                    content=ft.Row([
                        ft.Row([
                            ft.Icon(icon=ft.Icons.FILE_COPY, color="#14EFEF", size=15),
                            ft.Text("secure_auth.py", size=13, weight="bold", color="white"),
                        ], spacing=10),
                        ft.IconButton(
                            icon=ft.Icons.REMOVE_CIRCLE_OUTLINE,
                            icon_color="red",
                            icon_size=15,
                        )
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    bgcolor="#2C3232",
                    padding=ft.Padding(15, 10, 15, 10),
                    border_radius=8,
                    border=ft.Border.all(1, "#232D38")
                ),
            
            ], 
        ),
        bgcolor="#2630302C",
        padding=12,
        border_radius=10,
        border=ft.Border.all(1, "#14EFEF"),
        width=320
    )


    sandbox = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row([
                    ft.Icon(icon=ft.Icons.COMPUTER, color="#14EFEF", size=15),
                    ft.Text("Sandbox Code Refactoring", size=14, weight="bold", color="white")
                ], spacing=8),

                ft.Text("Simulate editing files in your editor. Click to 'save & stage' them below:", size=12, color="#989E9E"),
                
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text("Edit layout.py", size=11, color="#32CCDE", weight="bold"),
                            padding=ft.Padding(12, 4, 12, 4),
                            border=ft.Border.all(1, "#32CCDE"),
                            border_radius=15,
                            bgcolor="#282E2ED3"
                        ),
                        ft.Container(
                            content=ft.Text("Edit auth.py", size=11, color="#32CCDE", weight="bold"),
                            padding=ft.Padding(12, 4, 12, 4),
                            border=ft.Border.all(1, "#32CCDE"),
                            border_radius=15,
                            bgcolor="#282E2ED3"
                        ),
                    ],
                    spacing=10,
                )
            ],
            spacing=12,
        ),
        bgcolor="#2F343441",
        padding=18,
        border_radius=12,
        border=ft.Border.all(1, "#2A3847"),
        width=320
    )

    

    def create_commit_card(id, time, title, files):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Row([
                                ft.Icon(icon=ft.Icons.ALT_ROUTE, color="#14EFEF", size=16),
                                ft.Text(id, color="#14EFEF", weight="bold", size=13),
                            ], spacing=6),
                            ft.Text(time, color="#6C7A89", size=11),
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),

                    ft.Row(
                        controls=[
                            ft.Text(title, color="white", weight="bold", size=13),
                        ],
                    ),

                    ft.Row(
                        controls=[
                            ft.Icon(icon=ft.Icons.INSERT_DRIVE_FILE_OUTLINED, color="#6C7A89", size=14),
                            ft.Text(files, color="#6C7A89", size=11, italic=True),
                        ],
                        spacing=5,
                    ),

                    ft.Row(
                        controls=[
                            ft.CircleAvatar(
                                content=ft.Text("P", color="#164042", size=10, weight="bold"),
                                bgcolor="#14EFEF",
                                radius=10,
                            ),
                            ft.Text("by peem_coder", color="#6C7A89", size=11),
                        ],
                        spacing=6,
                    )
                ],
                spacing=8,
            ),
            bgcolor="#1B222A",
            padding=15,
            border_radius=10,
            border=ft.Border.all(1, "#2A3847")
        )
    
    repository_history = ft.Column(
        controls=[
            ft.Row(
                controls=[
                    ft.Icon(icon=ft.Icons.ACCESS_TIME, color="#D4A373", size=20),
                    ft.Text("Local Repository History", size=16, weight=ft.FontWeight.BOLD, color="white"),
                ],
                spacing=8
            ),
            create_commit_card(
                id="commit-a7b29",
                time="10:15 AM",
                title="🎨 Design: Revamp room controller layout with slider highlights",
                files="main.py, style.css"
            ),
            create_commit_card(
                id="commit-e4d81",
                time="Yesterday",
                title="⚡Logic: Integrate mathematical pass/fail averaging to grade calculator",
                files="calculator.py"
            ),
            create_commit_card(
                id="commit-f1c90",
                time="2 days ago",
                title="✨Init: Setup course directory and first welcoming window page layout",
                files="main.py, README.md"
            ),
        ],
        spacing=15,
        expand=True
    )

    page.floating_action_button = ft.FloatingActionButton(
        content=ft.Icon(icon=ft.Icons.ADD, color="#0B0C10", size=24),
        bgcolor="#14EFEF",
        tooltip="Git Commit",
    )
    page.floating_action_button_location = ft.FloatingActionButtonLocation.MINI_START_FLOAT

    left_side = ft.Column(
        controls=[staged_list, sandbox],
        spacing=20
    )

    main_content = ft.Row(
        controls=[left_side, repository_history],
        vertical_alignment=ft.CrossAxisAlignment.START,
        spacing=25
    )


    page.add(
        header,
        main_content,
    )

ft.run(main)