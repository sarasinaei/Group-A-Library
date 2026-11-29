import os
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.prompt import Prompt
from rich.rule import Rule
#---------------------------------------------------------
from models import Library, Book, Magazine, Member
from ui import clear_screen, print_page_header, build_items_table ,build_overdue_table
from charts import plot_top_borrowed_items


#########################variables
    # Initialize lists for the library
items = []
members = []
loans = []

    # Create the central library manager object
library = Library(items, members, loans)

console = Console()

# ==========================================

BANNER = r"""  _      _____ ____  _____  _____ ____  
 | |    |_   _|  _ \|  __ \|_   _/ __ \ 
 | |      | | | |_) | |__) | | || |  | |
 | |      | | |  _ <|  _  /  | || |  | |
 | |____ _| |_| |_) | | \ \ _| || |__| |
 |______|_____|____/|_|  \_\_____\____/ 
"""
#============================================Print Banner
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
#============================================Print Menu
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
    menu_table.add_row("[bold dim orange1]9.[/bold dim orange1]", "[bold dim orange1]Exit[/bold dim orange1]")

    panel = Panel(
        menu_table,
        title="[bold dim orange1]MENU[/bold dim orange1]",
        border_style="cyan",
        padding=(0, 3),
        expand=False
    )
    console.print(panel, justify="left")

#============================================Ask Continiue

def ask_continue():
    # Ask whether to add another item or return to the menu
    choice = input(
        "\nPress any key to try again, or 'b' to return to the menu: "
    )
    if choice.lower() == "b":
        return False
    else:
        return True

#=============================================================================================== 
#                                            Add Item 
#===============================================================================================  
def handle_add_item(library):
    while True:
        clear_screen()
        print_page_header("ADD NEW ITEM")
        try:
            item_type = int(Prompt.ask("[cyan]Item type (1: Book / 2: Magazine)[/cyan]"))

            if item_type != 1 and item_type != 2:
                console.print("\n[red]Please enter 1 or 2![/red]")

                if not ask_continue() :
                    return
            else:
                print("-" * 36)
                # Get the item details
                if item_type == 1:
                    item_id = input("   Item ID (e.g. B101): ").strip()
                else:
                    item_id = input("   Item ID (e.g. M101): ").strip()

                item_title = input("   Title: ").strip()
                author = input("   Author: ").strip()
                copies_input = input("   Total copies: ").strip()

                if copies_input.isdigit():
                    copies = int(copies_input)

                    # Create a book or magazine
                    if item_type == 1:
                        isbn = input("   ISBN: ").strip()
                        item = Book(
                            item_id=item_id,
                            title=item_title,
                            author=author,
                            copies=copies,
                            available=copies,
                            isbn=isbn
                        )
                    else:
                        issue = input("   Issue number: ").strip()
                        item = Magazine(
                            item_id=item_id,
                            title=item_title,
                            author=author,
                            copies=copies,
                            available=copies,
                            issue=issue
                        )

                    # Add the item to the library
                    library.add_item(item)

                    console.print(
                        f"\n[green]Item: [white]'{item_title}'[/white], "
                        f"with ID: [white]'{item.item_id}'[/white] "
                        f"successfully added[/green]"
                    )

                    if ask_continue() == False:
                        return

                else:
                    console.print("\n[red]Copies must be a number![/red]")

                    if not ask_continue():
                        return

        except ValueError:
            console.print("\n[red]Please enter a valid number![/red]")

            if not ask_continue():
                return

#=============================================================================================== 
#                                            Register Member 
#===============================================================================================  
def handle_register_member(library):
    while True:
        clear_screen()
        print_page_header("REGISTER NEW MEMBER")

        member_id = input("Enter Member ID (e.g. M001): ").strip()

        if not member_id:
            console.print("\n[red]Member ID cannot be empty![/red]")
            if not ask_continue():
                return
        else:
            name = input("Enter Full Name: ").strip()

            if not name:
                console.print("\n[red]Name cannot be empty![/red]")
                if not ask_continue():
                    return
            else:
                # Create Member object with correct parameters
                member = Member(member_id=member_id, name=name, active_loans=[])
                library.members.append(member)

                console.print(f"\n[green]Member: [white]'{name}'[/white] successfully registered with ID:[white]{member_id}[/white][/green]")
                
                if not ask_continue():
                    return

#=============================================================================================== 
#                                            Show Items 
#===============================================================================================      
def handle_show_items(library): 
    print_page_header("SHOW LIBRARY ITEMS")
    if not library.items:
        console.print("[yellow]No items found in the library![/yellow]")
    else:
        table = Table(title="Items List", border_style="cyan")
        table.add_column("Type", style="cyan")
        table.add_column("ID", style="green")
        table.add_column("Title", style="white")
        table.add_column("Author", style="magenta")
        table.add_column("Copies", style="yellow")
        table.add_column("Available", style="blue")

        for item in library.items:
            if type(item) == Book:
                item_type = "Book"
            else:
                item_type = "Magazine"

            table.add_row(
                item_type,
                str(item.item_id),
                str(item.title),
                str(item.author),
                str(item.copies),
                str(item.available)
            )

        console.print(table)

    input("\nPress Enter to return to menu...")

#=============================================================================================== 
#                                            Search Items 
#=============================================================================================== 
def handle_search_items(library):

    while True:
        clear_screen()
        print_page_header("SEARCH ITEMS")

        search_term = input(
            "Enter title or author keyword to search: "
        ).strip().lower()

        if not search_term:
            console.print("\n[red]Search term cannot be empty![/red]")
        else:
            found_items = []
            for item in library.items:
                if (search_term in item.title.lower() or 
                    search_term in item.author.lower()):
                    found_items.append(item)

            if found_items:
                clear_screen()
                table =build_items_table(found_items)
                clear_screen()
                console.print(table)
            else:
                console.print("\n[yellow]No items found matching your search.[/yellow]")

        
        if not ask_continue():
            return

#=============================================================================================== 
#                                            Borrow Item 
#===============================================================================================    
def handle_borrow_item():
    
    while True:
        clear_screen() 
        print_page_header("BORROW ITEMS")   
        member_id = input("Enter member ID: ").strip()
        item_id = input("Enter item ID: ").strip()

        member = None
        for m in library.members:
            if m.member_id == member_id:
                member = m
                break

        item = None
        for i in library.items:
            if i.item_id == item_id:
                item = i
                break

        if member is None:
            console.print("[red]Error! Member not found.[/red]")
        elif item is None:
            console.print("[red]Error! item not found.[/red]")
        else:
            loan = library.borrow(item, member)
            if loan is None:
                console.print("[red]Error! Borrowing failed (check active loans, duplicate, or availability).[/red]")
            else:
                console.print("[green]Item borrowed successfully![/green]")
                console.print(f"[green]Borrowed on: {loan.borrow_date} | Due Date: {loan.due_date}[/green]")

        if not ask_continue():
            return

#=============================================================================================== 
#                                            Return Item 
#===============================================================================================    
def handle_return_item():
    while True:
        clear_screen()
        print_page_header("RETURN ITEMS")

        # Get member and item IDs from user input
        member_id = input("Enter member ID: ").strip()
        item_id = input("Enter item ID: ").strip()

        member = None
        for m in library.members:
            if m.member_id == member_id:
                member = m
                break

        item = None
        for i in library.items:
            if i.item_id == item_id:
                item = i
                break

        if member is None:
            console.print("[red]Error! Member not found.[/red]")
        elif item is None:
            console.print("[red]Error! Item not found.[/red]")
        else:
            # return and calculate late fine
            fine = library.return_item(item, member)
            if fine is None:
                console.print("[red]Error! No active loan found for this member and item.[/red]")
            else:
                console.print("[green]Item returned successfully![/green]")
                if fine > 0:
                    console.print(f"[red]This item was overdue. Late fine to pay: ${fine:.2f}[/red]")
                else:
                    console.print("[green]Item returned on time. No fine.[/green]")

        if not ask_continue():
            return

#=============================================================================================== 
#                                            Overdue Report
#===============================================================================================    
def handle_overdue_report():
    while True:
        clear_screen()
        print_page_header("OVERDUE REPORT")
        
        overdue_loans = library.overdue_report()
        
        if not overdue_loans:
            console.print("[green]No overdue loans found![/green]")
        else:
            # call ui.py
            table, fines_table = build_overdue_table(library, overdue_loans)
            console.print(table)
            console.print(fines_table)
        
        if not ask_continue():
            return

#=============================================================================================== 
#                                            Main 
#===============================================================================================      
def main():
   
    while True:
        clear_screen()
        print_page_header("Library Management System")
        print_banner()
        print_menu()
        
        valid_input = False
        choice = None
        try:
            choice = int(Prompt.ask("[cyan]\nSelect an option (1-9)[/cyan]"))
            
            match choice:
                case 1:
                    handle_add_item(library)

                case 2:
                    handle_register_member(library)
                    
                case 3:
                    handle_show_items(library)

                case 4:
                    handle_search_items(library)
   
                case 5:
                    handle_borrow_item()

                case 6:
                    handle_return_item()

                case 7:
                    handle_overdue_report()

                case 8:
                    plot_top_borrowed_items(library)

                case 9:
                    # Exit program
                    print("\nExiting program. Goodbye!")
                    is_running = False

                case _:
                    print("Invalid option!")
                    input("\nPress Enter to continue...")
                    
        except ValueError:
            print("\nPlease enter a valid number!")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
