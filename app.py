import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import time

# Chi phí từ CFS (Cost Function Server)
COST_PAINT = 7
COST_ADD = 10
COST_REMOVE = 5

class AStarInteractiveApp:
    def __init__(self, root):
        self.root = root
        self.root.title("A* Search Object Convertor - Step by Step")
        self.root.geometry("1150x850")
        self.root.configure(bg="#f1f2f6")

        self.matrix_a = {} 
        self.matrix_b = {}
        self.current_color = "dodgerblue"
        self.is_running = False

        self.setup_ui()

    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#0a3d62", pady=15)
        header.pack(fill=tk.X)
        tk.Label(header, text="HỆ THỐNG TRUY XUẤT A* (STATE SPACE SEARCH)", 
                 fg="white", bg="#0a3d62", font=("Arial", 14, "bold")).pack()

        # Palette
        palette = tk.Frame(self.root, bg="#f1f2f6", pady=10)
        palette.pack()
        colors = ["dodgerblue", "red", "green", "pink", "orange", "white"]
        for c in colors:
            btn = tk.Button(palette, bg=c, width=3, command=lambda col=c: self.set_color(col))
            btn.pack(side=tk.LEFT, padx=2)

        # Workspace
        workspace = tk.Frame(self.root, bg="#f1f2f6")
        workspace.pack(pady=10)

        self.canvas_a = self.create_grid(workspace, "VẬT THỂ A (START STATE)", "A")
        self.canvas_b = self.create_grid(workspace, "VẬT THỂ B (GOAL STATE)", "B")

        # Controls
        btn_frame = tk.Frame(self.root, bg="#f1f2f6")
        btn_frame.pack(pady=10)
        
        self.run_btn = tk.Button(btn_frame, text="CHẠY THUẬT TOÁN A*", bg="#f39c12", fg="white", 
                                 font=("Arial", 12, "bold"), padx=25, command=self.start_a_star)
        self.run_btn.pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="RESET", bg="#747d8c", fg="white", command=self.clear_all).pack(side=tk.LEFT)

        # Log & Cost
        info_frame = tk.Frame(self.root, bg="#f1f2f6")
        info_frame.pack(fill=tk.BOTH, expand=True, padx=50)

        self.log_text = tk.Text(info_frame, height=12, font=("Consolas", 10), state=tk.DISABLED)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.cost_frame = tk.Frame(info_frame, bg="white", bd=2, relief="solid", padx=20)
        self.cost_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        tk.Label(self.cost_frame, text="TỔNG CHI PHÍ G(n)", font=("Arial", 10, "bold"), bg="white").pack(pady=10)
        self.cost_val_lbl = tk.Label(self.cost_frame, text="0", font=("Arial", 35, "bold"), fg="#e67e22", bg="white")
        self.cost_val_lbl.pack()
        self.h_lbl = tk.Label(self.cost_frame, text="Heuristic H(n): 0", font=("Arial", 9), bg="white", fg="#7f8c8d")
        self.h_lbl.pack(pady=5)

    def create_grid(self, parent, title, m_type):
        f = tk.Frame(parent, bg="#f1f2f6", padx=15); f.pack(side=tk.LEFT)
        tk.Label(f, text=title, font=("Arial", 10, "bold")).pack(pady=5)
        c = tk.Canvas(f, width=250, height=250, bg="white", highlightthickness=1)
        c.pack()
        for i in range(6):
            c.create_line(i*50, 0, i*50, 250, fill="#f0f0f0")
            c.create_line(0, i*50, 250, i*50, fill="#f0f0f0")
        c.bind("<Button-1>", lambda e: self.on_click(e, m_type))
        return c

    def set_color(self, col): self.current_color = col

    def on_click(self, event, m_type):
        if self.is_running: return
        x, y = event.x // 50, event.y // 50
        matrix = self.matrix_a if m_type == "A" else self.matrix_b
        canvas = self.canvas_a if m_type == "A" else self.canvas_b
        if self.current_color == "white":
            if (x, y) in matrix: del matrix[(x, y)]
        else: matrix[(x, y)] = self.current_color
        self.redraw(canvas, matrix)

    def redraw(self, canvas, matrix):
        canvas.delete("blk")
        for (x, y), col in matrix.items():
            canvas.create_rectangle(x*50, y*50, (x+1)*50, (y+1)*50, fill=col, outline="white", tags="blk")

    def log(self, msg):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, msg + "\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)

    def clear_all(self):
        self.matrix_a.clear(); self.matrix_b.clear()
        self.redraw(self.canvas_a, self.matrix_a); self.redraw(self.canvas_b, self.matrix_b)
        self.cost_val_lbl.config(text="0", fg="#e67e22")
        self.log_text.config(state=tk.NORMAL); self.log_text.delete('1.0', tk.END); self.log_text.config(state=tk.DISABLED)

    # --- THUẬT TOÁN A* ---
    def get_h(self, current_matrix):
        """Hàm Heuristic: Đếm số ô khác biệt còn lại"""
        h_score = 0
        coords = set(current_matrix.keys()) | set(self.matrix_b.keys())
        for c in coords:
            if current_matrix.get(c) != self.matrix_b.get(c):
                h_score += 1
        return h_score

    def start_a_star(self):
        if not self.matrix_a and not self.matrix_b: return
        self.is_running = True
        self.run_btn.config(state=tk.DISABLED)
        self.log(">>> KHỞI CHẠY A* SEARCH <<<")
        
        # Start state
        current_state = dict(self.matrix_a)
        self.process_a_star_step(current_state, 0)

    def process_a_star_step(self, current_dict, g_cost):
        h_score = self.get_h(current_dict)
        self.h_lbl.config(text=f"Heuristic H(n): {h_score}")
        
        if h_score == 0:
            self.log(f"==> ĐÃ ĐẾN ĐÍCH. TỔNG CHI PHÍ G(n): {g_cost}")
            self.cost_val_lbl.config(fg="#2ed573")
            self.is_running = False
            self.run_btn.config(state=tk.NORMAL)
            return

        # Tìm ô sai khác đầu tiên để xử lý (A* đơn giản hóa cho mô phỏng)
        coords = set(current_dict.keys()) | set(self.matrix_b.keys())
        target_coord = None
        for c in sorted(list(coords)): # Chọn theo thứ tự ưu tiên tọa độ
            if current_dict.get(c) != self.matrix_b.get(c):
                target_coord = c
                break
        
        x, y = target_coord
        # Hiệu ứng quét A*
        ra = self.canvas_a.create_rectangle(x*50, y*50, (x+1)*50, (y+1)*50, outline="blue", width=4)
        
        ca, cb = current_dict.get((x,y)), self.matrix_b.get((x,y))
        step_cost = 0
        
        if ca and not cb:
            step_cost = COST_REMOVE
            self.log(f"A* chọn ({x},{y}): Xóa khối (Scale-). Cost +{step_cost}")
            del current_dict[(x,y)]
        elif not ca and cb:
            step_cost = COST_ADD
            self.log(f"A* chọn ({x},{y}): Thêm khối (Scale+). Cost +{step_cost}")
            current_dict[(x,y)] = cb
        else:
            step_cost = COST_PAINT
            self.log(f"A* chọn ({x},{y}): Đổi màu (Paint). Cost +{step_cost}")
            current_dict[(x,y)] = cb

        new_g = g_cost + step_cost
        
        # Cập nhật UI
        self.root.after(400, lambda: self.update_and_continue(current_dict, new_g, ra))

    def update_and_continue(self, next_dict, next_g, ra):
        self.canvas_a.delete(ra)
        self.redraw(self.canvas_a, next_dict)
        self.cost_val_lbl.config(text=str(next_g))
        self.process_a_star_step(next_dict, next_g)

if __name__ == "__main__":
    root = tk.Tk()
    app = AStarInteractiveApp(root)
    root.mainloop()