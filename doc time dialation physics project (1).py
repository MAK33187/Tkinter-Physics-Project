import tkinter as tk
import math
import time
import random
from tkinter import simpledialog, messagebox


sim_dt = 0.05    
max_beta = 0.99  

def compute_gamma(beta):
    return float("inf") if beta >= 1 else 1 / math.sqrt(1 - beta**2)

start_root = tk.Tk()
start_root.title("Time Dilation Visualizer - Start")
start_root.geometry("600x400")
start_root.configure(bg="#0d0d1a")

title_label = tk.Label(start_root, text="⏱️ Time Dilation Visualizer",
                       font=("Helvetica", 22, "bold"), fg="#00ffcc", bg="#0d0d1a")
title_label.pack(pady=100)

def start_app():
    start_root.destroy()
    run_simulation()

start_button = tk.Button(start_root, text="Start Simulation ▶",
                         font=("Helvetica", 14, "bold"), bg="#334455", fg="white",
                         relief="flat", padx=20, pady=10, command=start_app)
start_button.pack()

credit_label = tk.Label(start_root, text="Python Tkinter Project By Abdul Rafay , M.Ali , Abdul Bar , Hassan Iqbal",
                        font=("Helvetica", 10), fg="gray", bg="#0d0d1a")
credit_label.pack(side="bottom", pady=20)


def run_simulation():
    root = tk.Tk()
    root.title("⏱️ Time Dilation Visualizer")
    root.configure(bg="#0d0d1a")

    canvas_w, canvas_h = 950, 600
    canvas = tk.Canvas(root, width=canvas_w, height=canvas_h, bg="#0d0d1a", highlightthickness=0)
    canvas.pack()

    
    stars = []
    for _ in range(80):
        x, y = random.randint(0, canvas_w), random.randint(0, canvas_h)
        r = random.randint(1, 2)
        stars.append([canvas.create_oval(x, y, x+r, y+r, fill="white", outline=""), r])

    def animate_stars():
        for star, r in stars:
            alpha = random.randint(150, 255)
            color = f"#{alpha:02x}{alpha:02x}{alpha:02x}"
            canvas.itemconfig(star, fill=color)
        root.after(300, animate_stars)

    
    beta_var = tk.DoubleVar(value=0.3)

    def start_quiz():
        q = random.choice([
            ("At β=0.6, what is γ?", round(compute_gamma(0.6), 2)),
            ("At β=0.9, γ ≈ ?", round(compute_gamma(0.9), 2)),
            ("If Earth=10s, β=0.8 → ship time?", round(10/compute_gamma(0.8), 2))
        ])
        ans = simpledialog.askstring("Quiz", q[0])
        
        if ans:
            try:
                if abs(float(ans)-q[1]) < 0.1:
                    messagebox.showinfo("Quiz", "✅ Correct!")
                else:
                    messagebox.showinfo("Quiz", f"❌ Wrong. Answer: {q[1]}")
            except (ValueError, TypeError):
                messagebox.showinfo("Quiz", f"Answer: {q[1]}")

    def update_fact():
        nonlocal current_fact_index
        new_index = random.randint(0, len(facts) - 1)
        while new_index == current_fact_index:
            new_index = random.randint(0, len(facts) - 1)
        current_fact_index = new_index
        facts_label.config(text=facts[current_fact_index])

    current_fact_index = -1
    facts = [
        "The universe is constantly expanding, and its expansion is accelerating.",
        "Dark matter and dark energy make up about 95% of the universe.",
        "A black hole is so dense that not even light can escape its gravity.",
        "Quantum entanglement states that two particles can be linked, no matter the distance between them.",
        "Sound cannot travel in the vacuum of space.",
        "According to Einstein's relativity, time slows down the faster you move.",
        "The temperature of empty space (the cosmic microwave background) is about -270.45°C."
    ]

    control_frame = tk.Frame(root, bg="#0d0d1a")
    control_frame.pack(side="top", pady=10)

    speed_label = tk.Label(control_frame, text="Speed (β):", font=("Helvetica", 12), fg="#00ffcc", bg="#0d0d1a")
    speed_label.pack(side="left", padx=5)

    speed_slider = tk.Scale(control_frame, from_=0.0, to=max_beta, resolution=0.01,
                             orient="horizontal", variable=beta_var,
                             length=200, bg="#0d0d1a", fg="white", troughcolor="#222244", highlightthickness=0)
    speed_slider.pack(side="left", padx=5)

    gamma_label = tk.Label(control_frame, text="γ = 1.000", font=("Helvetica", 12), fg="#ffcc00", bg="#0d0d1a")
    gamma_label.pack(side="left", padx=20)

    quiz_button = tk.Button(control_frame, text="❓ Physics Quiz", command=start_quiz, bg="#334455", fg="white", relief="flat", padx=10)
    quiz_button.pack(side="left", padx=20)

    facts_frame = tk.Frame(control_frame, bg="#0d0d1a")
    facts_frame.pack(side="left", padx=40)
    facts_label = tk.Label(facts_frame, text="", wraplength=200, font=("Helvetica", 10, "italic"), fg="white", bg="#0d0d1a")
    facts_label.pack()
    facts_button = tk.Button(facts_frame, text="Next Fact", command=update_fact, bg="#334455", fg="white", relief="flat")
    facts_button.pack()

    
    def create_clock(x, y, label, glow_color):
        radius = 65
        canvas.create_oval(x-radius-5, y-radius-5, x+radius+5, y+radius+5, fill="", outline=glow_color, width=4)
        canvas.create_oval(x-radius, y-radius, x+radius, y+radius, fill="#111933", outline=glow_color, width=3)
        hand = canvas.create_line(x, y, x, y-radius+10, width=3, fill="#ff5555")
        canvas.create_text(x, y+radius+30, text=label, fill="white", font=("Helvetica", 13, "bold"))
        digital = canvas.create_text(x, y+radius+50, text="00:00:00", fill="#00ffcc", font=("Helvetica", 12, "bold"))
        return {"x": x, "y": y, "r": radius, "hand": hand, "digital": digital}

    earth_clock = create_clock(200, 160, "🌍 Earth Clock", "#33ccff")
    ship_clock  = create_clock(750, 160, "🚀 Ship Clock", "#ff9933")

    def update_clock(clock, time_s):
        angle = - (time_s % 60) * 6
        x0, y0, r = clock["x"], clock["y"], clock["r"]
        x = x0 + r * 0.8 * math.sin(math.radians(angle))
        y = y0 - r * 0.8 * math.cos(math.radians(angle))
        canvas.coords(clock["hand"], x0, y0, x, y)
        h, m, s = int(time_s//3600), int((time_s%3600)//60), int(time_s%60)
        canvas.itemconfig(clock["digital"], text=f"{h:02}:{m:02}:{s:02}")

   
    ship_y = 400
    ship = canvas.create_polygon(0,0,0,0,0,0, fill="#ff6600", outline="#ffeeaa", width=2)
    ship_trails = []

    def update_ship(x):
        size = 25
        points = [x+size, ship_y, x-size, ship_y-size, x-size, ship_y+size]
        canvas.coords(ship, *points)
        trail = canvas.create_line(x-size, ship_y, x-size-20, ship_y, fill="#ffaa00", width=3)
        ship_trails.append(trail)
        if len(ship_trails) > 25:
            canvas.delete(ship_trails.pop(0))

    
    plot_x0, plot_y0 = 270, 570
    plot_w, plot_h = 400, 90
    canvas.create_rectangle(plot_x0, plot_y0-plot_h, plot_x0+plot_w, plot_y0, outline="#555", fill="#141b33")
    canvas.create_text(plot_x0+plot_w/2, plot_y0-plot_h-20, text="γ vs β", fill="#ffffff", font=("Helvetica", 12, "bold"))

    def draw_gamma_curve():
        steps = 200
        for i in range(steps):
            b1, b2 = i/steps * max_beta, (i+1)/steps * max_beta
            g1, g2 = 1/math.sqrt(1-b1*b1), 1/math.sqrt(1-b2*b2)
            x1 = plot_x0 + (b1/max_beta) * plot_w
            y1 = plot_y0 - (min(g1,7)-1)/(7-1) * plot_h
            x2 = plot_x0 + (b2/max_beta) * plot_w
            y2 = plot_y0 - (min(g2,7)-1)/(7-1) * plot_h
            canvas.create_line(x1,y1,x2,y2, fill="#44ddff")

    draw_gamma_curve()
    gamma_dot = canvas.create_oval(0,0,0,0, fill="#ff4444", outline="")

    
    info_panel_x0 = 700
    canvas.create_rectangle(info_panel_x0, 300, 920, 500, outline="#66ccff", width=2, fill="#101526")
    info_text = """🛰️ Special Relativity:
• Moving clocks tick slower
• Factor γ = 1/sqrt(1-β²)
• β = v/c (fraction of light)
• Earth sees Ship Clock slower"""
    canvas.create_text(810, 400, text=info_text, fill="#eeeeee", font=("Helvetica", 11), anchor="center")

    
    coord_time, ship_time = 0, 0

    def update():
        nonlocal coord_time, ship_time
        beta = beta_var.get()
        gamma = 1/math.sqrt(1-beta*beta) if beta < 1 else float("inf")

        coord_time += sim_dt
        ship_time += sim_dt/gamma if gamma < float("inf") else 0

        update_clock(earth_clock, coord_time)
        update_clock(ship_clock, ship_time)
        
        speed_label.config(text=f"Speed (β): {beta:.2f}  ({beta*100:.1f}% of c)")
        gamma_label.config(text=f"γ = {gamma:.3f}" if gamma < float("inf") else "γ = ∞")

        ship_start_x = 100
        track_length = info_panel_x0 - ship_start_x - 30
        pos = (coord_time*beta*200) % track_length
        update_ship(ship_start_x + pos)

        gx = plot_x0 + (beta/max_beta) * plot_w
        gy = plot_y0 - (min(gamma,7)-1)/(7-1) * plot_h
        canvas.coords(gamma_dot, gx-6, gy-6, gx+6, gy+6)

        root.after(int(sim_dt*1000), update)

    animate_stars()
    update()
    update_fact()
    root.mainloop()

start_root.mainloop()
