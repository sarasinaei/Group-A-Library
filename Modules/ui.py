import os
from rich.table import Table
from rich import box
from rich.rule import Rule
from rich.console import Console

from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt

console = Console()

#===============================================================Print Banner
BANNER = r"""  _      _____ ____  _____  _____ ____  
 | |    |_   _|  _ \|  __ \|_   _/ __ \ 
 | |      | | | |_) | |__) | | || |  | |
 | |      | | |  _ <|  _  /  | || |  | |
 | |____ _| |_| |_) | | \ \ _| || |__| |
 |______|_____|____/|_|  \_\_____\____/ 
"""

def print_banner():
    
    banner_text = Text()
    banner_text.append(BANNER, style="bold blue1")

    panel = Panel(
        banner_text,
        #title="[bold orange_red1]LIBRARY MANAGEMENT SYSTEM[/bold orange_red1]",
        border_style="cyan",
        padding=(0, 0),
        expand=False
    )
    console.print(panel, justify="left")
#===============================================================Print Menu
def print_menu():
    menu_table = Table.grid(padding=(0, 1))
    menu_table.add_column(justify="right", style="cyan", width=3)
    menu_table.add_column(style="white")

    menu_table.add_row("1.", "Add item")
    menu_table.add_row("2.", "Register member")
    menu_table.add_row("3.", "Show items")
    menu_table.add_row("4.", "Search items")
    menu_table.add_row("5.", "Borrow item")
    menu_table.add_row("6.", "Return item")
    menu_table.add_row("7.", "Overdue report")
    menu_table.add_row("8.", "Charts & Stats")
    menu_table.add_row("[bold orange1]9.[/bold orange1]", "[bold orange1]Exit[/bold orange1]")


    panel = Panel(
        menu_table,
        title="[bold orange1]Main Menu[/bold orange1]",
        border_style="cyan",
        padding=(0, 3),
        expand=False
    )
    console.print(panel, justify="left")
#===============================================================Login system
def login_system():
    # Authenticate user with admin / Py@12345 (max 3 attempts).
    max_attempts = 3
    for attempt in range(1, max_attempts + 1):
       
        print_page_header("Library Management System")
        
        login_content = (
            f"[bold blue1]{BANNER}[/bold blue1]\n"
            f"[bold bright_green]Attempt [bold white]{attempt}[/bold white] of {max_attempts}[/bold bright_green]"
            )

        console.print(
            Panel(
                login_content,
                title="User Login",
                border_style="cyan",
                #width=50
                padding=(0, 0),
                expand=False
            )
        )
        console. print("\nPlease sign in to your account:")
        username = Prompt.ask("\n[orange1]Username[/orange1]").strip()
        password = Prompt.ask("\n[orange1]Password[/orange1]", password=True)
        
        if username == "admin" and password == "Py@12345":
            console.print()
            show_success("Login successful! Loading system...")
            Prompt.ask("\n[dim]Press Enter to continue...[/dim]")
            return True
        else:
            remaining = max_attempts - attempt
            if remaining > 0:
                console.print()
                show_error(f"Invalid login details! {remaining} attempt(s) remaining.")
                Prompt.ask("\n[dim]Press Enter to try again...[/dim]")
            else:
                console.print()
                show_error("Too many failed attempts. Access denied!")
                Prompt.ask("\n[dim]Press Enter to exit...[/dim]")
                
    return False

#===============================================================Display 4 status messages with colors
def show_success(message):
    console.print(f"[bold green]{message}[/bold green]")

def show_warning(message):
    console.print(f"[bold yellow]{message}[/bold yellow]")

def show_error(message):
    console.print(f"[bold red]{message}[/bold red]")

def show_info(message):
    console.print(f"[bold cyan]{message}[/bold cyan]")

#===============================================================Clear Screen
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
#===============================================================Print Page Header
def print_page_header(title):
    clear_screen()
    console.print(Rule(f"[bold orange1]{title}[/bold orange1]", style="bold deep_sky_blue4\n"))
    console.print()
#===============================================================Ask Continue
def ask_continue():
    # Ask whether to add another item or return to the menu
    choice = Prompt.ask("\n[dim]Press any key to try again, or 'b' to return to the menu[/dim]")
   
    if choice.lower() == "b":
        return False
    else:
        return True

#===============================================================get_member_id

def get_member_id():
    #get a numeric member ID  and attach the P- 
    while True:
        input_digit = input("Enter member ID number (digits only, e.g. 101): ").strip()
        if input_digit.isdigit():
            return "P-" + input_digit
        else:
            show_error("Member ID must contain digits only!")
            if not ask_continue():
                return None

        ##title="[bold cyan]  S E A R C H   R E S U L T S  [/bold cyan]",

###############################################################################################################################################
def build_items_table(items, title="\n\n[bold cyan] I T E M S   L I S T [/bold cyan]"):
    
    table = Table(
        title=title,
        box=box.ROUNDED,
        border_style="bold cyan",
        header_style="bold white",
        show_lines=True,
        #row_styles=["", "dim"]
    )
    table.add_column("Type", justify="center", style="bold bright_cyan")
    table.add_column("ID", justify="center", style="bold bright_yellow")
    table.add_column("Title", justify="left", style="bold bright_green ")
    table.add_column("Author", style="bold bright_magenta", no_wrap=True)
    table.add_column("Copies", justify="center", style="bold bright_blue")
    table.add_column("Available", justify="center", style="bold bright_red")
    table.add_column("ISBN / Issue", justify="center", style="pale_violet_red1")

    for item in items:
        # Find Book Or Magazine 
        try:
            val = item.isbn
            item_type = "Book"
        except AttributeError:
            try:
                val = item.issue
                item_type = "Magazine"
            except AttributeError:
                val = "-"
                item_type = "Unknown"

        table.add_row(
            item_type,
            str(item.item_id),
            str(item.title),
            str(item.author),
            str(item.copies),
            str(item.available),
            str(val)
        )
    
    return table

#===============================================================Build Table (overdue & fine table)
def build_overdue_table(library, active_loans):

    table = Table(
        title="\n\n[bold cyan]  A C T I V E   L O A N S   R E P O R T    [/bold cyan]",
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
        if is_late :
            days_late = loan.days_late()
            fine = item.calculate_fine(days_late) if item else 0
            total_fine += fine

            fines_table.add_row(
                member_name,
                item_title,
                str(days_late),
                f"${fine:.2f}"
            )

    fines_table.add_row("","","[bold white]TOTAL:[/bold white]",f"[bold red]${total_fine:.2f}[/bold red]")

    return table, fines_table

