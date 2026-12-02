import tkinter as tk
from tkinter import ttk
import math

class MeterBridge:
    def __init__(self, root):
        self.root = root
        root.title("Meter Bridge | Class 12 Physics Practical")
        root.geometry("1100x720")
        root.minsize(900, 620)
        self.R = tk.DoubleVar(value=5.0)
        self.X = tk.DoubleVar(value=5.0)
        self.l = tk.DoubleVar(value=50.0)
        self.voltage = tk.DoubleVar(value=2.0)
        self.power = tk.BooleanVar(value=False)
        self.key = tk.BooleanVar(value=False)
        self.drag = False
        self.make_ui()
        self.draw()

    def make_ui(self):
        self.root.configure(bg="#e4e9e8")
        tk.Label(self.root, text="METER BRIDGE EXPERIMENT",
                 font=("Arial", 20, "bold"), bg="#e4e9e8",
                 fg="#23343a").pack(pady=(12, 2))
        tk.Label(self.root, text="Wheatstone bridge method • One-metre wire • Centre-zero galvanometer",
                 bg="#e4e9e8", fg="#52636a").pack(pady=(0, 10))

        body = tk.Frame(self.root, bg="#e4e9e8")
        body.pack(fill="both", expand=True, padx=14, pady=8)

        self.canvas = tk.Canvas(body, bg="#c9b18a", highlightthickness=2,
                                highlightbackground="#765a37")
        self.canvas.pack(side="left", fill="both", expand=True, padx=(0, 12))
        self.canvas.bind("<Configure>", lambda e: self.draw())
        self.canvas.bind("<Button-1>", self.begin_drag)
        self.canvas.bind("<B1-Motion>", self.move_jockey)
        self.canvas.bind("<ButtonRelease-1>", lambda e: setattr(self, "drag", False))

        panel = tk.Frame(body, bg="#fafaf5", width=250, bd=2, relief="groove")
        panel.pack(side="right", fill="y")
        panel.pack_propagate(False)
        tk.Label(panel, text="EXPERIMENT CONTROLS", font=("Arial", 12, "bold"),
                 bg="#fafaf5", fg="#26363b").pack(pady=12)

        self.slider(panel, "Known resistance R (Ω)", self.R, 1, 20, .5)
        self.slider(panel, "Unknown resistance X (Ω)", self.X, 1, 20, .5)
        self.slider(panel, "DC supply (V)", self.voltage, .5, 5, .1)
        self.slider(panel, "Jockey position l (cm)", self.l, 1, 99, 1)

        ttk.Separator(panel).pack(fill="x", padx=12, pady=8)
        tk.Checkbutton(panel, text="Power ON", variable=self.power,
                       command=self.draw, bg="#fafaf5").pack(anchor="w", padx=14)
        tk.Checkbutton(panel, text="Close key", variable=self.key,
                       command=self.draw, bg="#fafaf5").pack(anchor="w", padx=14)
        ttk.Button(panel, text="Find balance point",
                   command=self.balance).pack(fill="x", padx=12, pady=(12, 5))
        ttk.Button(panel, text="Reset experiment",
                   command=self.reset).pack(fill="x", padx=12, pady=5)

        self.info = tk.Label(panel, text="", justify="left", wraplength=215,
                             bg="#fafaf5", fg="#26363b", font=("Arial", 9))
        self.info.pack(fill="x", padx=12, pady=12)

        self.answer = tk.Label(self.root, text="", bg="#e4e9e8",
                               fg="#26363b", font=("Arial", 11, "bold"))
        self.answer.pack(pady=(0, 12))

    def slider(self, parent, label, variable, low, high, step):
        tk.Label(parent, text=label, bg="#fafaf5", fg="#34474d",
                 font=("Arial", 9, "bold")).pack(anchor="w", padx=12, pady=(5, 0))
        tk.Scale(parent, variable=variable, from_=low, to=high,
                 resolution=step, orient="horizontal", length=215,
                 showvalue=True, command=lambda _v: self.draw(),
                 bg="#fafaf5", highlightthickness=0).pack(padx=8)

    def needle_meter(self, x, y, w, h, value):
        c = self.canvas
        c.create_oval(x, y, x+w, y+h, fill="#27343a", outline="#101719", width=3)
        c.create_oval(x+7, y+7, x+w-7, y+h-7, fill="#f5f3e8",
                      outline="#aab2b2", width=2)
        cx, cy = x+w/2, y+h*.68
        radius = min(w, h)*.36
        for n in range(-10, 11, 2):
            a = math.radians(-90+n*6)
            c.create_line(cx+math.cos(a)*(radius-7), cy+math.sin(a)*(radius-7),
                          cx+math.cos(a)*radius, cy+math.sin(a)*radius,
                          fill="#273238", width=2)
            c.create_text(cx+math.cos(a)*(radius-20), cy+math.sin(a)*(radius-20),
                          text=str(n), font=("Arial", 8), fill="#273238")
        c.create_text(cx, y+h*.48, text="G", font=("Arial", 17, "bold"), fill="#263238")
        c.create_text(cx, y+h*.57, text="GALVANOMETER",
                      font=("Arial", 7, "bold"), fill="#526168")
        a = math.radians(-90+max(-10, min(10, value))*6)
        c.create_line(cx, cy, cx+math.cos(a)*(radius-7),
                      cy+math.sin(a)*(radius-7), fill="#bf3028", width=3, arrow="last")
        c.create_oval(cx-5, cy-5, cx+5, cy+5, fill="#303b40")

    def draw(self):
        if not hasattr(self, "canvas"):
            return
        c = self.canvas
        c.delete("all")
        W, H = max(760, c.winfo_width()), max(400, c.winfo_height())
        c.create_rectangle(12, 12, W-12, H-12, fill="#b98d57",
                           outline="#76532f", width=4)
        c.create_text(W/2, 32, text="METER BRIDGE APPARATUS",
                      font=("Arial", 15, "bold"), fill="#49351f")

        left, right = 65, W-65
        mid = W/2
        wire_y = int(H*.57)

        # Bridge board and resistance gaps
        c.create_rectangle(left, 72, right, 178, fill="#d6d8d2",
                           outline="#596365", width=3)
        c.create_rectangle(left+12, 84, right-12, 166, fill="#eeeeE6",
                           outline="#9da5a2")
        for x, label in ((W*.30, "KNOWN RESISTANCE R"),
                         (W*.70, "UNKNOWN RESISTANCE X")):
            c.create_text(x, 98, text=label, font=("Arial", 9, "bold"), fill="#344044")
            c.create_rectangle(x-82, 112, x+82, 153, fill="#b8c1c0",
                               outline="#4f5a5c", width=2)
            pts = []
            for j in range(13):
                pts.extend((x-68+j*11.3, 133+(-11 if j % 2 else 11)))
            c.create_line(*pts, fill="#596365", width=2)

        # One metre wire and scale
        c.create_rectangle(left+8, wire_y-24, right-8, wire_y+30,
                           fill="#e8e6dc", outline="#606a6c", width=2)
        x1, x2 = left+35, right-35
        c.create_line(x1, wire_y, x2, wire_y, fill="#b8792b", width=5)
        for i in range(101):
            px = x1+(x2-x1)*i/100
            tick = 13 if i % 10 == 0 else 7 if i % 5 == 0 else 3
            c.create_line(px, wire_y-tick/2, px, wire_y+tick/2,
                          fill="#30383a")
            if i % 20 == 0:
                c.create_text(px, wire_y+17, text=str(i),
                              font=("Arial", 8), fill="#30383a")
        c.create_text(mid, wire_y+41, text="ONE-METRE BRIDGE WIRE (cm)",
                      font=("Arial", 9, "bold"), fill="#49351f")

        # Draggable jockey
        jx = x1+(x2-x1)*self.l.get()/100
        c.create_polygon(jx, wire_y-49, jx-15, wire_y-28, jx+15, wire_y-28,
                         fill="#e5e8e5", outline="#344044", width=2)
        c.create_line(jx, wire_y-28, jx, wire_y+1, fill="#344044", width=4)
        c.create_oval(jx-5, wire_y-5, jx+5, wire_y+5,
                      fill="#b52b25", outline="#70201c")
        c.create_text(jx, wire_y-61, text=f"{self.l.get():.1f} cm",
                      font=("Arial", 9, "bold"), fill="#24343a")

        # Galvanometer, key, battery and connecting leads
        gy = H-112
        self.needle_meter(left+12, gy-72, 150, 145, self.deflection())
        c.create_rectangle(W*.43, gy-22, W*.57, gy+20,
                           fill="#d5d9d5", outline="#4b5557", width=2)
        c.create_text(mid, gy-2, text="KEY", font=("Arial", 10, "bold"), fill="#283438")
        c.create_line(W*.48, gy-10, W*.50, gy-23, fill="#283438", width=3)
        c.create_rectangle(W*.72, gy-22, W*.95, gy+20,
                           fill="#37464b", outline="#172126", width=2)
        c.create_rectangle(W*.73, gy-15, W*.94, gy+13,
                           fill="#ecebe1", outline="#9aa3a0")
        c.create_text(W*.835, gy-1, text=f"DC SOURCE  {self.voltage.get():.1f} V",
                      font=("Arial", 9, "bold"), fill="#27343a")
        wire_color = "#a62e28" if self.power.get() else "#37464b"
        c.create_line(left+88, gy-72, left+88, wire_y+30, fill=wire_color, width=3)
        c.create_line(left+88, wire_y+30, x1, wire_y, fill=wire_color, width=3)
        c.create_line(mid, gy-22, jx, wire_y-5, fill="#273e4b", width=2)
        c.create_line(W*.835, gy-22, x2, wire_y, fill="#273e4b", width=3)

        c.create_text(mid, H-24,
                      text=f"Power: {'ON' if self.power.get() else 'OFF'}    |    Key: {'CLOSED' if self.key.get() else 'OPEN'}",
                      font=("Arial", 9, "bold"), fill="#3c3022")

        balance = 100*self.R.get()/(self.R.get()+self.X.get())
        d = self.deflection()
        self.info.config(text=f"Balance length = {balance:.2f} cm\n"
                              f"Jockey position = {self.l.get():.1f} cm\n"
                              f"Galvanometer = {'zero (null)' if abs(d)<.15 else ('right' if d>0 else 'left')} deflection\n\n"
                              f"At balance: X = R × (100 − l) / l")
        self.answer.config(text=f"Calculated X = {self.R.get()*(100-self.l.get())/self.l.get():.2f} Ω"
                                f"     |     Set X = {self.X.get():.2f} Ω")

    def deflection(self):
        balance = 100*self.R.get()/(self.R.get()+self.X.get())
        if not self.power.get() or not self.key.get():
            return 0
        return max(-10, min(10, (self.l.get()-balance)*.55))

    def begin_drag(self, event):
        self.drag = True
        self.move_jockey(event)

    def move_jockey(self, event):
        if not self.drag:
            return
        W = max(760, self.canvas.winfo_width())
        x1, x2 = 100, W-100
        pos = max(1, min(99, (event.x-x1)/(x2-x1)*100))
        self.l.set(round(pos, 1))
        self.draw()

    def balance(self):
        self.l.set(round(100*self.R.get()/(self.R.get()+self.X.get()), 1))
        self.draw()

    def reset(self):
        self.R.set(5)
        self.X.set(5)
        self.l.set(50)
        self.voltage.set(2)
        self.power.set(False)
        self.key.set(False)
        self.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = MeterBridge(root)
    root.mainloop()
