import flet as ft
import asyncio
from datetime import date
from core.db import connect
from core.repo import get_due_today, get_overdue

def _revision_cards(topic_list):
    """Get revision cards"""
    cards = []
    for topic in topic_list:
        card =  ft.Card(
                content=ft.ListTile(
                    title=ft.Text(topic["title"]),
                    subtitle=ft.Text(f"Day {topic['interval']} revision")
                )
            )
        cards.append(card)
    return cards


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

    conn = connect()
    due_today_list = get_due_today(conn, date.today())
    overdue_list = get_overdue(conn, date.today())

    await asyncio.sleep(1.0)
    page.clean()
    page.horizontal_alignment = ft.CrossAxisAlignment.START
    page.padding = 20
    page.add(
        ft.Text("Today", size=50),
        ft.Text(date.today().strftime("%A, %d %B %Y"), size=25)
    )

    display_list = ([ft.Text("Due today")]+ 
                   _revision_cards(due_today_list)+ 
                   [ft.Text("Overdue")]+
                   _revision_cards(overdue_list)
    )
    page.add(
        ft.ListView(controls=display_list,
                    spacing=8,
                    expand=True
                    )
    )

ft.run(main)