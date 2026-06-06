import tkinter as tk
from tkinter import ttk, messagebox
import heapq
from PIL import Image, ImageTk
import os

# =========================
# University Locations
# প্রতিটি স্থানের নাম List আকারে রাখা হয়েছে
# Index দিয়েই Graph-এর Node বোঝানো হবে
# =========================
places = [
    "Bus Stand",
    "Washroom",
    "Info Desk",
    "Exit Gate",
    "Main Gate",
    "CSE Dept",
    "Garage",
    "Canteen"
]

# =========================
# Graph (Distance in Meter)
# Adjacency List Representation
# Format: (Neighbor Node, Distance)
# =========================
graph = {
    0: [(1, 10), (2, 8), (3, 23)],
    1: [(0, 10), (2, 10), (5, 30)],
    2: [(0, 8), (1, 10), (4, 20), (3, 25)],
    3: [(0, 23), (2, 25), (4, 15)],
    4: [(2, 20), (5, 35), (6, 30), (3, 15)],
    5: [(1, 30), (4, 35), (7, 35)],
    6: [(4, 30)],
    7: [(5, 35)]
}

# =========================
# Dijkstra Algorithm
# Source থেকে সব Node-এর Shortest Distance বের করে
# =========================
def dijkstra(source, destination):

    # মোট Node সংখ্যা
    n = len(places)

    # শুরুতে সব Distance Infinity ধরা হয়েছে
    distance = [float('inf')] * n

    # Path Track করার জন্য Parent Array
    parent = [-1] * n

    # Source থেকে Source এর Distance = 0
    distance[source] = 0

    # Priority Queue (Distance, Node)
    pq = [(0, source)]

    while pq:

        # সবচেয়ে কম Distance-এর Node বের করা
        dist, current = heapq.heappop(pq)

        # পুরনো Entry হলে Skip
        if dist > distance[current]:
            continue

        # Current Node-এর সব Neighbor Check
        for neighbor, weight in graph[current]:

            # নতুন Distance Calculate
            new_distance = distance[current] + weight

            # Shorter Path পেলে Update
            if new_distance < distance[neighbor]:

                distance[neighbor] = new_distance
                parent[neighbor] = current

                # Priority Queue-তে Add
                heapq.heappush(
                    pq,
                    (new_distance, neighbor)
                )

    return distance, parent


# =========================
# Parent Array ব্যবহার করে
# Final Route তৈরি করে
# =========================
def get_path(parent, destination):

    route = []

    # Destination থেকে Source পর্যন্ত Backtracking
    while destination != -1:

        route.append(
            places[destination]
        )

        destination = parent[destination]

    # Route উল্টে Source → Destination করা
    route.reverse()

    return route


# =========================
# Route Animation
# User কে চলার Simulation দেখায়
# =========================
def animate_route(route, index=0):

    if index < len(route):

        result_area.insert(
            tk.END,
            f"🚶 Moving To: {route[index]}\n"
        )

        # Auto Scroll
        result_area.see(tk.END)

        # 800 ms পরে পরবর্তী Location দেখাবে
        root.after(
            800,
            lambda: animate_route(route, index + 1)
        )

    else:

        result_area.insert(
            tk.END,
            "\n✅ Destination Reached!\n"
        )


# =========================
# Button Click করলে
# Shortest Route বের করবে
# =========================
def find_route():

    # Combobox থেকে Selected Index নেওয়া
    source = source_box.current()
    destination = destination_box.current()

    # একই Location Select করলে Warning
    if source == destination:

        messagebox.showwarning(
            "Warning",
            "Select different locations!"
        )
        return

    # Dijkstra Run
    distance, parent = dijkstra(
        source,
        destination
    )

    # Route না থাকলে
    if distance[destination] == float('inf'):

        result_area.delete(1.0, tk.END)
        result_area.insert(
            tk.END,
            "No Route Found!"
        )
        return

    # Final Route তৈরি
    route = get_path(
        parent,
        destination
    )

    # আগের Result Clear
    result_area.delete(1.0, tk.END)

    # Result Display
    result_area.insert(
        tk.END,
        "SMART ROUTE RESULT\n\n"
        f"From: {places[source]}\n"
        f"To: {places[destination]}\n"
        f"Distance: {distance[destination]} m\n\n"
        "Route:\n"
        + " ➜ ".join(route)
        + "\n\nJOURNEY:\n\n"
    )

    # Animation Start
    animate_route(route)


# =========================
# Result Box Clear করার Function
# =========================
def clear_result():
    result_area.delete(1.0, tk.END)


# =========================
# Main Window Create
# =========================
root = tk.Tk()

# Window Background Color
root.configure(bg="#F5F7FA")

# Window Title
root.title(
    "Smart Route Finder - Varendra University (1st Floor)"
)

# Window Size
root.geometry("1300x780")

# Resize Disable
root.resizable(False, False)


# =========================
# Main Layout Frame
# =========================
main_frame = tk.Frame(root)
main_frame.pack(fill="both", expand=True)

# Left Side: Controls + Result
left_frame = tk.Frame(main_frame)
left_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# Right Side: Map Image
right_frame = tk.Frame(main_frame, width=350)
right_frame.pack(side="right", fill="y")


# =========================
# Title Label
# =========================
tk.Label(
    left_frame,
    text="VU Smart Navigator",
    font=("Segoe UI", 24, "bold"),
    fg="#1E3A8A"
).pack(pady=10)


# =========================
# Input Section
# =========================
frame = tk.Frame(left_frame)
frame.pack(pady=10)

# Source Selection
tk.Label(frame, text="From:").grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)

source_box = ttk.Combobox(
    frame,
    values=places,
    state="readonly",
    width=25
)

source_box.grid(row=0, column=1)

# Default Source
source_box.current(0)

# Destination Selection
tk.Label(frame, text="To:").grid(
    row=1,
    column=0,
    padx=5,
    pady=5
)

destination_box = ttk.Combobox(
    frame,
    values=places,
    state="readonly",
    width=25
)

destination_box.grid(row=1, column=1)

# Default Destination
destination_box.current(1)

# Route Search Button
tk.Button(
    frame,
    text="Find Route",
    command=find_route
).grid(
    row=2,
    column=0,
    pady=10
)

# Clear Button
tk.Button(
    frame,
    text="Clear",
    command=clear_result
).grid(
    row=2,
    column=1,
    pady=10
)


# =========================
# Result Display Area
# =========================
result_area = tk.Text(
    left_frame,
    width=50,
    height=25,
    font=("Consolas", 11)
)

result_area.pack(pady=10)


# =========================
# Map Image Load Section
# =========================
try:

    # বর্তমান ফোল্ডার থেকে Image Path নেওয়া
    img_path = os.path.join(
        os.path.dirname(__file__),
        "map7.jpeg"
    )

    # Image Open
    img = Image.open(img_path)

    # GUI-এর জন্য Resize
    img = img.resize((600, 650))

    # Tkinter Compatible Image
    map_img = ImageTk.PhotoImage(img)

    # Image Show
    map_label = tk.Label(
        right_frame,
        image=map_img
    )

    map_label.pack(
        padx=5,
        pady=10
    )

    # Image Reference Store
    # না রাখলে Image disappear হতে পারে
    map_label.image = map_img

except Exception as e:

    # Image না পেলে Error Message
    tk.Label(
        right_frame,
        text="Map image not found!\nPut map7.jpeg\nin same folder.",
        fg="red",
        font=("Arial", 10)
    ).pack(pady=20)


# =========================
# GUI Run
# Event Loop Start
# =========================
root.mainloop()