import matplotlib.pyplot as plt


def plot_top_borrowed_items(library):
    # Count loans per item
    borrow_counts = {}
    for loan in library.loans:
        item_id = loan.item_id
        if item_id in borrow_counts:
            borrow_counts[item_id] += 1
        else:
            borrow_counts[item_id] = 1

    if not borrow_counts:
        print("No loan records found.")
        return

    # Sort and take top 5
    items_list = []
    for item_id, count in borrow_counts.items():
        items_list.append((count, item_id))

    items_list = sorted(items_list, reverse=True)
    top_items = items_list[:5]

    top_names = []
    top_counts = []
    for count, item_id in top_items:
        top_names.append(item_id)
        top_counts.append(count)

    # Figure and dark background
    fig = plt.figure(figsize=(8, 5), facecolor='black')
    ax = plt.axes()
    ax.set_facecolor('black')

    # Bars
    bars = ax.bar(
        top_names,
        top_counts,
        color='royalblue',
        edgecolor='white',
        linewidth=0.8,
        width=0.5
    )

    # Title and axis labels
    ax.set_title("Top 5 Borrowed Items", fontsize=15, fontweight='bold', color='orange', pad=20)
    ax.set_xlabel("Item ID", fontsize=11, fontweight='bold', color='white', labelpad=10)
    ax.set_ylabel("Borrow Count", fontsize=11, fontweight='bold', color='white', labelpad=10)

    # Ticks styling (x-axis tick labels set to orange)
    ax.tick_params(axis='x', colors='orange', labelsize=10)
    ax.tick_params(axis='y', colors='white', labelsize=10)

    # Border lines (spines)
    for spine in ax.spines.values():
        spine.set_color('gray')

    # Horizontal grid lines
    ax.grid(axis='y', linestyle='--', alpha=0.3, color='white')

    # Value labels on top of bars
    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f'{height}',
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 5),
            textcoords="offset points",
            ha='center',
            va='bottom',
            color='orange',
            fontweight='bold',
            fontsize=11
        )

    ax.set_ylim(0, max(top_counts) + 1)
    plt.tight_layout()
    plt.show()
    plt.close()
