import matplotlib.pyplot as plt

# Create and display a Matplotlib bar chart of the top 5 most-borrowed items 
def plot_top_borrowed_items(library):
    # For each item ID in loans fill borrow{}
    borrow_counts = {}
    for loan in library.loans:
        item_id = loan.item_id
        if item_id in borrow_counts:
            borrow_counts[item_id] += 1
        else:
            borrow_counts[item_id] = 1

    if not borrow_counts:
        print("\n[Warning] No loan is available to generate the chart.")
        return

    # Convert borrow counts to a list of tuples and sort
    items_list = []
    for item_id in borrow_counts:
        count = borrow_counts[item_id]
        items_list.append((count, item_id))
    
    # Sort in descending order and keep only the top 5
    items_list = sorted(items_list, reverse=True)
    top_items = items_list[:5]

    top_ids = []
    top_counts = []
    for item in top_items:
        top_counts.append(item[0])
        top_ids.append(item[1])


    # Create the bar chart and display it
    
    bars =plt.bar(top_ids, top_counts, color='skyblue', edgecolor='navy', width=0.6)
    plt.title("Top 5 Borrowed Items" , fontsize=14, fontweight='bold', color='darkorange', pad=15)
    plt.xlabel("Item ID", fontsize=12, fontweight='bold', color='navy')
    plt.ylabel("Borrow Count", fontsize=12, fontweight='bold', color='darkblue')
    plt.xticks(rotation=30, ha='right', fontsize=10)
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.ylim(0, max(top_counts) * 1.15)
    plt.bar_label(bars, padding=3, fontsize=11, fontweight='bold', color='darkorange')
    
    plt.tight_layout()
    plt.show()  

fig = plt.figure(figsize=(8, 5), facecolor='black')
ax = plt.axes()
ax.set_facecolor('black')
