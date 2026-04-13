import tkinter as tk
from tkinter import ttk, messagebox

# Thiết lập chi phí chuẩn theo yêu cầu logic
COST_PAINT = 7   # Sơn lại
COST_ADD = 10    # Thêm khối (Scale/Insert)
COST_REMOVE = 5  # Xóa khối (Scale/Delete)

class StepByStepFinalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Object Convertor - Step by Step Analysis")
        self.root.geometry("1000x850")
        self.root.configure(bg="#f1f2f6")

        self.matrix_a = {} 
        self.matrix_b = {}
        self.current_color = "dodgerblue"
        self.is_running = False
        self.total_accumulated_cost = 0

        self.setup_ui()

    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#2f3542", pady=15)
        header.pack(fill=tk.X)
        tk.Label(header, text="PHÂN TÍCH CHI PHÍ BIẾN ĐỔI CHI TIẾT (STEP-BY-STEP)", 
                 fg="white", bg="#2f3542", font=("Arial", 14, "bold")).pack()

        # Thanh chọn màu
        palette = tk.Frame(self.root, bg="#f1f2f6", pady=10)
        palette.pack()
        tk.Label(palette, text="Bút màu: ", bg="#f1f2f6", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
        for c in ["dodgerblue", "red", "green", "pink", "orange", "white"]:
            btn = tk.Button(palette, bg=c, width=3, command=lambda col=c: self.set_color(col))
            btn.pack(side=tk.LEFT, padx=2)

        # Khu vực vẽ
        workspace = tk.Frame(self.root, bg="#f1f2f6")
        workspace.pack(pady=10)

        self.canvas_a = self.create_grid(workspace, "VẬT THỂ A (NGUỒN)", "A")
        self.canvas_b = self.create_grid(workspace, "VẬT THỂ B (ĐÍCH)", "B")

        # Điều khiển
        btn_frame = tk.Frame(self.root, bg="#f1f2f6")
        btn_frame.pack(pady=10)
        
        self.run_btn = tk.Button(btn_frame, text="BẮT ĐẦU QUÉT TỪNG Ô", bg="#2ed573", fg="white", 
                                 font=("Arial", 12, "bold"), padx=20, pady=5, command=self.start_analysis)
        self.run_btn.pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="LÀM MỚI (RESET)", bg="#747d8c", fg="white", command=self.clear_all).pack(side=tk.LEFT)

        # Log & Cost Display
        info_frame = tk.Frame(self.root, bg="#f1f2f6")
        info_frame.pack(fill=tk.BOTH, expand=True, padx=50)

        # Bảng Log
        self.log_text = tk.Text(info_frame, height=12, font=("Consolas", 10), state=tk.DISABLED, bg="white")
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # BẢNG TỔNG COST (Rất quan trọng)
        self.cost_display_frame = tk.Frame(info_frame, bg="#ffffff", bd=2, relief="solid", padx=20)
        self.cost_display_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        tk.Label(self.cost_display_frame, text="TỔNG CHI PHÍ", font=("Arial", 12, "bold"), bg="white").pack(pady=10)
        self.cost_val_lbl = tk.Label(self.cost_display_frame, text="0", font=("Arial", 40, "bold"), fg="#ff4757", bg="white")
        self.cost_val_lbl.pack(pady=20)
        tk.Label(self.cost_display_frame, text="đơn vị (units)", font=("Arial", 10), bg="white").pack()

    def create_grid(self, parent, title, m_type):
        f = tk.Frame(parent, bg="#f1f2f6", padx=15)
        f.pack(side=tk.LEFT)
        tk.Label(f, text=title, font=("Arial", 10, "bold"), bg="#f1f2f6").pack(pady=5)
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
        self.total_accumulated_cost = 0
        self.cost_val_lbl.config(text="0", fg="#ff4757")
        self.log_text.config(state=tk.NORMAL); self.log_text.delete('1.0', tk.END); self.log_text.config(state=tk.DISABLED)

    def start_analysis(self):
        if not self.matrix_a and not self.matrix_b:
            messagebox.showwarning("Chú ý", "Hãy vẽ gì đó lên ma trận A hoặc B trước!")
            return
        self.is_running = True
        self.run_btn.config(state=tk.DISABLED)
        self.total_accumulated_cost = 0
        self.cost_val_lbl.config(text="0")
        self.log(">>> BẮT ĐẦU QUY TRÌNH OBJECT CONVERTOR <<<")
        self.scan_cell(0, 0)

    def scan_cell(self, x, y):
        # Hiệu ứng quét vàng
        ra = self.canvas_a.create_rectangle(x*50, y*50, (x+1)*50, (y+1)*50, outline="#ffa502", width=3)
        rb = self.canvas_b.create_rectangle(x*50, y*50, (x+1)*50, (y+1)*50, outline="#ffa502", width=3)
        
        ca, cb = self.matrix_a.get((x, y)), self.matrix_b.get((x, y))
        cost = 0
        
        if ca != cb:
            if ca and not cb: cost = COST_REMOVE; msg = f"Ô ({x},{y}): Thừa -> Xóa (-). Cost +{cost}"
            elif not ca and cb: cost = COST_ADD; msg = f"Ô ({x},{y}): Thiếu -> Thêm (+). Cost +{cost}"
            else: cost = COST_PAINT; msg = f"Ô ({x},{y}): Đổi màu ({ca}->{cb}). Cost +{cost}"
            
            self.total_accumulated_cost += cost
            self.log(msg)
            self.cost_val_lbl.config(text=str(self.total_accumulated_cost))

        # Tốc độ quét (200ms mỗi ô)
        self.root.after(200, lambda: self.finish_step(x, y, ra, rb))

    def finish_step(self, x, y, ra, rb):
        self.canvas_a.delete(ra); self.canvas_b.delete(rb)
        nx, ny = (x + 1, y) if x < 4 else (0, y + 1)
        if ny < 5: self.scan_cell(nx, ny)
        else:
            self.log(f"==> HOÀN TẤT. TỔNG CHI PHÍ CUỐI CÙNG: {self.total_accumulated_cost}")
            self.cost_val_lbl.config(fg="#2ed573") # Đổi sang màu xanh khi xong
            self.is_running = False
            self.run_btn.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk()
    app = StepByStepFinalApp(root)
    root.mainloop()