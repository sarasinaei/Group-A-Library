import os
from rich.table import Table
from rich import box
from rich.rule import Rule
from rich.console import Console
from datetime import date


console = Console()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_page_header(title):
    clear_screen()
    console.print(Rule(f"[bold dim orange1]{title}[/bold dim orange1]", style="cyan"))
    console.print()

def build_items_table(items):
        #Create table
    table = Table(
        title="[bold cyan]  S E A R C H   R E S U L T S  [/bold cyan]",
        box=box.ROUNDED,
        show_lines=True,
        header_style="bold orange1 on blue",
        row_styles=["", "dim"]
    )    
    table.add_column("ID", justify="center", style="bright_yellow")
    table.add_column("Title", justify="left", style="bright_green bold")
    table.add_column("Author", style="bright_magenta", no_wrap=True)
    table.add_column("Copies", justify="center", style="white")
    table.add_column("Available", justify="center", style="bright_cyan")
    table.add_column("ISBN / Issue", justify="center", style="bright_blue")

        

        # ۳. پیمایش تک‌تک آیتم‌های موجود در لیست
    for item in items:
        # ۴. بررسی امن نوع شیء بدون استفاده از کدهای ممنوعه یا دستکاری کلاس‌ها
        try:
            # سعی می‌کنیم ویژگی isbn را بخوانیم (اگر کتاب باشد موفق می‌شود)
            val = item.isbn
        except AttributeError:
            try:
                # اگر کتاب نبود، سعی می‌کنیم ویژگی issue را بخوانیم (اگر مجله باشد موفق می‌شود)
                val = item.issue
            except AttributeError:
                # اگر هیچ‌کدام نبود، مقدار پیش‌فرض در نظر می‌گیریم
                val = "-"

        # ۵. اضافه کردن سطر به جدول با مقادیر استخراج‌شده
        table.add_row(
            str(item.item_id),
            item.title,
            item.author,
            str(item.copies),
            str(item.available),
            str(val),
        )

    return table



#===================================================================================================


def build_overdue_table(library, active_loans):
    # Active loans (show all active loans with their status)
    table = Table(
        title="\n[bold cyan]  A C T I V E   L O A N S   R E P O R T    [/bold cyan]",
        box=box.ROUNDED,
        border_style="cyan",
        show_lines=True
    )
    table.add_column("Member", style="cyan" , justify='center' , header_style= "bold white")
    table.add_column("Item", style="green" , justify='center' , header_style="bold white")
    table.add_column("Borrowed", style="magenta", justify='center' , header_style="bold white")
    table.add_column("Due", style="yellow", justify='center',header_style="bold white")
    table.add_column("Status", style="bold", justify='center' ,header_style="bold white")

    total_fine = 0
    # Fine table (for loans that are overdue)
    fines_table = Table(
        title="\n[bold orange1]   F I N E S  R E P O R T   [/bold orange1]",
        box=box.ROUNDED,
        border_style="orange1",
        show_lines=True
    )
    fines_table.add_column("Member", style="cyan", justify='center')
    fines_table.add_column("Item", style="green", justify='center')
    fines_table.add_column("Days Late", style="magenta", justify='center')
    fines_table.add_column("Fine ($)", style="green3", justify='center')

    for loan in active_loans:
        # Find member
        member = None
        for m in library.members:
            if m.member_id == loan.member_id:
                member = m
                break

        # Find item
        item = None
        for i in library.items:
            if i.item_id == loan.item_id:
                item = i
                break

        member_name = member.name if member else "Unknown"
        item_title = item.title if item else "Unknown"

        # Determine status (ontime / overdue)
        is_late = loan.is_overdue()
        if is_late:
            status_display = "[bold bright_red]Overdue[/bold bright_red]"
        else:
            status_display = "[bold bright_green]On time[/bold bright_green]"       


        # Add row to the main active loans table
        table.add_row(
            member_name,
            item_title,
            str(loan.borrow_date),
            str(loan.due_date),
            status_display
        )

        # Add in fines table if overdue
        if loan.is_overdue():
            days_late = loan.days_late()
            fine = item.calculate_fine(days_late) if item else 0
            total_fine += fine

            fines_table.add_row(
                member_name,
                item_title,
                str(days_late),
                f"${fine:.2f}"
            )

    #ُیی فخفشم بهدث 
    fines_table.add_row("","","[bold white]TOTAL:[/bold white]",f"[bold red]${total_fine:.2f}[/bold red]")

    return table, fines_table

