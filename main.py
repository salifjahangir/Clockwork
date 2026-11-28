import flet as ft
import asyncio
from datetime import date

async def main(page: ft.Page):
    page.title = "Clockwork"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(
        ft.Column(
            controls=[
                ft.Icon(ft.Icons.SCHOOL, size=80),
                ft.Text("Clockwork", size=30, weight = ft.FontWeight.BOLD),
                ft.Text("Developed by Salif Jahangir", size=15),
                ft.Text("In the valley of Kashmir", size=13),
                ft.ProgressRing(width=30, height=30)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )
    )

    await asyncio.sleep(1.0)
    page.clean()
    page.horizontal_alignment = ft.CrossAxisAlignment.START
    page.add(
        ft.Text("Today", size=50),
        ft.Text(date.today().strftime("%A, %d %B %Y"), size=25)
    )

ft.run(main)