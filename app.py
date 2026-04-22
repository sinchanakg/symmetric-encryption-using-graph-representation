import tkinter as tk
from tkinter import messagebox

from encryption import GraphEncryptor
from decryption import GraphDecryptor
from graph import GraphDrawer

from PIL import Image, ImageTk, ImageDraw, ImageFilter
import numpy as np


class FrontPage:
    def __init__(self, root, start_callback):
        self.root = root
        self.start_callback = start_callback

        self.root.title("Welcome - Graph Encryption System")
        self.root.geometry("900x600")
        self.root.configure(bg="black")

        
        top_frame = tk.Frame(root, bg="black")
        top_frame.pack(pady=20, fill="x")

        
        self.left_logo_img = None
        try:
            img1 = Image.open("jnnce.png")   # <-- change to your left logo file
            img1 = img1.resize((120, 120), Image.LANCZOS)
            self.left_logo_img = ImageTk.PhotoImage(img1)
            left_logo_label = tk.Label(top_frame, image=self.left_logo_img, bg="black")
            left_logo_label.pack(side="left", padx=30)
        except Exception:
            left_logo_label = tk.Label(top_frame, text="LOGO 1", fg="#00ffcc", bg="black", font=("Arial", 10, "bold"))
            left_logo_label.pack(side="left", padx=30)

    
        college_label = tk.Label(
            top_frame,
            text="JAWAHARLAL NEHRU NEW COLLEGE OF ENGINEERING\nDepartment of Computer Science and Engineering",
            font=("Arial", 20, "bold"),
            fg="#32CC9E",
            bg="black",
            justify="center"
        )
        college_label.pack(side="left", expand=True)

        
        self.right_logo_img = None
        try:
            img2 = Image.open("nes.png")  
            img2 = img2.resize((130, 130), Image.LANCZOS)
            self.right_logo_img = ImageTk.PhotoImage(img2)
            right_logo_label = tk.Label(top_frame, image=self.right_logo_img, bg="black")
            right_logo_label.pack(side="right", padx=30)
        except Exception:
            right_logo_label = tk.Label(top_frame, text="LOGO 2", fg="#00ffcc", bg="black", font=("Arial", 10, "bold"))
            right_logo_label.pack(side="right", padx=30)

     
        title = tk.Label(
            root,
            text="SYMMETRIC ENCRYPTION USING GRAPH REPRESENTATION",
            font=("Arial", 20, "bold"),
            fg="#00ffcc",
            bg="black"
        )
        title.pack(pady=20)

       
        details_frame = tk.Frame(root, bg="black")
        details_frame.pack(pady=20)

        
        team_label = tk.Label(
            details_frame,
            text="\n SINCHANA K G \t\t 4JN22CS159" 
            "\n\n SRUJANA R PATEL\t 4JN22CS166" \
            "\n\n UTHPALA R \t\t4JN22CS181" \
            "\n\n ANAGHA C R\t\t 4JN23CS401",
            font=("Arial", 12),
            fg="#00ffcc",
            bg="black",
            justify="left"
        )
        team_label.pack(side="left", padx=40)

        
        guide_label = tk.Label(
            details_frame,
            text="GUIDE:\tMr.Nandish M",
            font=("Arial", 12),
            fg="#00ffaa",
            bg="black",
            justify="left"
        )
        guide_label.pack(side="left", padx=40)

       
        start_btn = tk.Button(
            root,
            text="continue",
            command=self._start,
            width=20,
            font=("Arial", 14, "bold"),
            bg="#00ffcc",
            fg="black",
            relief="flat"
        )
        start_btn.pack(pady=30)

    def _start(self):
       
        for widget in self.root.winfo_children():
            widget.destroy()
        self.start_callback()


# ============================================================
#                      MAIN APP UI
# ============================================================
class AppUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph Encryption System (Fixed Key)")
        self.root.geometry("900x600")

        
        try:
            self.bg_img = Image.open("p4.jpg")  # your background image file
        except FileNotFoundError:
            self.bg_img = Image.new("RGB", (900, 600), "black")

        self.canvas = tk.Canvas(self.root, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)

        self.container = tk.Frame(
            self.canvas,
            bg="#000000",
            highlightthickness=0,
            bd=0
        )

        self.canvas.bind("<Configure>", self._redraw_bg)

       
        self.encryptor = GraphEncryptor()
        self.decryptor = GraphDecryptor()
        self.drawer = GraphDrawer()

        self.plaintext = tk.StringVar()

       
        self.cipher = None
        self.special = None
        self.key = None
        self.adj = None
        self.nodes = None

        self.enc_time = None
        self.dec_time = None
        self.graph_time = None

        self.last_encrypted_plaintext = None

        self._setup_menu()
        self.show_main_page()

    
    def _setup_menu(self):
        menubar = tk.Menu(self.root)

      
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=filemenu)

        
        aboutmenu = tk.Menu(menubar, tearoff=0)
        aboutmenu.add_command(label="About Project", command=self.show_about)
        menubar.add_cascade(label="About", menu=aboutmenu)

        self.root.config(menu=menubar)

    def show_about(self):
        messagebox.showinfo(
            "About Project",
            "Graph-Based Symmetric Encryption System\n\n"
            "College : JAWAHARLAL NEHRU NEW COLLEGE OF ENGINEERING\n"
            "Team    : SINCHANA, SRUJANA, UTHPALA, ANAGHA\n"
            "Guide   : Mr.NANDISH\n\n"
            "This project implements a symmetric encryption model\n"
            "using graph representation, adjacency matrices and matrix\n"
            "operations to provide secure encryption and decryption."
        )


    
    def _add_hover(self, btn):
        def on_in(e):
            btn.configure(bg="#00ffaa", fg="black")

        def on_out(e):
            btn.configure(bg="#00ffcc", fg="black")

        btn.bind("<Enter>", on_in)
        btn.bind("<Leave>", on_out)

    def _create_btn(self, parent, text, cmd, width=15):
        btn = tk.Button(
            parent,
            text=text,
            command=cmd,
            width=width,
            font=("Arial", 12),
            bg="#00ffcc",
            fg="black",
            relief="flat"
        )
        self._add_hover(btn)
        return btn

    
    def _redraw_bg(self, event=None):
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        if w <= 0 or h <= 0:
            return

        self.canvas.delete("all")

        bg_resized = self.bg_img.resize((w, h), Image.LANCZOS)
        self.canvas.bg_tk = ImageTk.PhotoImage(bg_resized)
        self.canvas.create_image(0, 0, image=self.canvas.bg_tk, anchor="nw")

        self.container.update_idletasks()
        cw = max(self.container.winfo_reqwidth(), 500)
        ch = max(self.container.winfo_reqheight(), 300)

        cx, cy = w // 2, h // 2

        glow = Image.new("RGBA", (cw + 40, ch + 40), (0, 0, 0, 0))
        gdraw = ImageDraw.Draw(glow)
        for i in range(15):
            alpha = max(0, 120 - i * 8)
            color = (88, 233, 221, alpha)
            gdraw.rounded_rectangle(
                (20 - i, 20 - i, cw + 20 + i, ch + 20 + i),
                radius=20 + i,
                outline=color,
                width=2
            )
        self.canvas.glow_tk = ImageTk.PhotoImage(glow)
        self.canvas.create_image(
            cx - cw // 2 - 20,
            cy - ch // 2 - 20,
            image=self.canvas.glow_tk,
            anchor="nw"
        )

        left = max(0, cx - cw // 2)
        top = max(0, cy - ch // 2)
        right = min(w, left + cw)
        bottom = min(h, top + ch)
        if right - left < cw:
            left = max(0, right - cw)
        if bottom - top < ch:
            top = max(0, bottom - ch)

        region = bg_resized.crop((left, top, left + cw, top + ch))
        blurred = region.filter(ImageFilter.GaussianBlur(radius=8)).convert("RGBA")

        dark_overlay = Image.new("RGBA", (cw, ch), (0, 0, 0, 80))
        glass = Image.alpha_composite(blurred, dark_overlay)

        mask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), radius=20, fill=255)

        glass_panel = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        glass_panel.paste(glass, (0, 0), mask)

        self.canvas.glass_tk = ImageTk.PhotoImage(glass_panel)
        self.canvas.create_image(
            cx - cw // 2,
            cy - ch // 2,
            image=self.canvas.glass_tk,
            anchor="nw"
        )

        self.canvas.create_window(cx, cy, window=self.container)

    
    def _clear_container(self):
        for w in self.container.winfo_children():
            w.destroy()
        self._redraw_bg()


    def clear_all(self):
        self.plaintext.set("")
        self.cipher = None
        self.special = None
        self.key = None
        self.adj = None
        self.nodes = None
        self.enc_time = None
        self.dec_time = None
        self.graph_time = None
        self.last_encrypted_plaintext = None
        messagebox.showinfo("Cleared", "All data has been cleared.")

    
    def _matrix_str(self, mat):
        return np.array2string(
            mat,
            max_line_width=10**9,
            threshold=mat.size,
            edgeitems=mat.size
        )

    
    def show_main_page(self):
        self._clear_container()

        frame = tk.Frame(
            self.container,
            padx=20,
            pady=20,
            bg="#000000",
            highlightthickness=0,
            bd=0
        )

        tk.Label(
            frame,
            text="Graph Encryption System",
            font=("Arial", 18, "bold"),
            fg="#00ffcc",
            bg="#000000"
        ).pack(pady=(5, 15))

        tk.Label(
            frame,
            text="Enter text to Encrypt:",
            font=("Arial", 14),
            fg="#00ffcc",
            bg="#000000"
        ).pack(pady=(0, 10))

        tk.Entry(
            frame,
            textvariable=self.plaintext,
            width=50,
            font=("Arial", 12),
            fg="#00ffcc",
            bg="#111111",
            insertbackground="#00ffcc",
            relief="flat"
        ).pack(pady=10)

        btn_frame = tk.Frame(frame, bg="#000000")
        btn_frame.pack(pady=20)

        self._create_btn(btn_frame, "Encrypt", self.show_encrypt_page).grid(row=0, column=0, padx=8)
        self._create_btn(btn_frame, "Show Graph", self.show_graph_page).grid(row=0, column=1, padx=8)
        self._create_btn(btn_frame, "Clear", self.clear_all).grid(row=0, column=2, padx=8)

        frame.pack()
        self._redraw_bg()

   
    def show_encrypt_page(self):
        text = self.plaintext.get().strip()
        if not text:
            messagebox.showerror("Error", "Please enter text to encrypt!")
            return

        try:
            self.cipher, self.special, self.key, self.adj, self.nodes, self.enc_time = \
                self.encryptor.encrypt(text)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        self.last_encrypted_plaintext = text

        self._clear_container()
        frame = tk.Frame(self.container, padx=20, pady=20,
                         bg="#000000", highlightthickness=0, bd=0)

        tk.Label(
            frame,
            text="Encryption Result",
            font=("Arial", 16, "bold"),
            fg="#00ffcc",
            bg="#000000"
        ).pack(pady=10)

        text_frame = tk.Frame(frame, bg="#000000")
        text_frame.pack(pady=10, fill="both", expand=True)

        output = tk.Text(
            text_frame,
            wrap="none",
            font=("Courier", 10),
            bg="#111111",
            fg="#00ffcc",
            insertbackground="#00ffcc",
            borderwidth=0
        )
        output.pack(side="left", fill="both", expand=True)

        y_scroll = tk.Scrollbar(text_frame, orient="vertical", command=output.yview)
        y_scroll.pack(side="right", fill="y")
        output.configure(yscrollcommand=y_scroll.set)

        x_scroll = tk.Scrollbar(frame, orient="horizontal", command=output.xview)
        x_scroll.pack(fill="x")
        output.configure(xscrollcommand=x_scroll.set)

        adj_str = self._matrix_str(self.adj)
        cipher_str = self._matrix_str(self.cipher)

        output.insert(tk.END, f"Original Text:\n{text}\n\n")
        output.insert(tk.END, f"Fixed Key (K):\n{self.key}\n\n")
        output.insert(tk.END, f"Adjacency Matrix (A):\n{adj_str}\n\n")
        output.insert(tk.END, f"Cipher Matrix (C = K * A):\n{cipher_str}\n\n")
        output.insert(tk.END, f"Encryption time: {self.enc_time:.6f} seconds\n")

        output.configure(state='disabled')

        btn_frame = tk.Frame(frame, bg="#000000")
        btn_frame.pack(pady=10)

        self._create_btn(btn_frame, "Decrypt", self.show_decrypt_page, width=10).grid(row=0, column=0, padx=8)
        self._create_btn(btn_frame, "Back", self.show_main_page, width=10).grid(row=0, column=1, padx=8)

        frame.pack(fill="both", expand=True)
        self._redraw_bg()

    
    def show_decrypt_page(self):

        if self.cipher is None or self.key is None or self.special is None:
            messagebox.showerror("Error", "Please encrypt first!")
            return

        current_text = self.plaintext.get().strip()
        if self.last_encrypted_plaintext and current_text and current_text != self.last_encrypted_plaintext:
            messagebox.showwarning(
                "Warning",
                "The text was changed.\nPlease encrypt the new text before decrypting!"
            )
            return

        cipher_str = self._matrix_str(self.cipher)

        recovered, self.dec_time = self.decryptor.decrypt(
            self.cipher, self.special, self.key
        )

        decrypted_text = (
            f"\n{recovered}\n\n"
            f"Decryption time: {self.dec_time:.6f} seconds\n"
        )

        self._clear_container()
        frame = tk.Frame(
            self.container,
            padx=20,
            pady=20,
            bg="#000000",
            highlightthickness=0,
            bd=0
        )

        tk.Label(
            frame,
            text="Decryption Result",
            font=("Arial", 16, "bold"),
            fg="#00ffcc",
            bg="#000000"
        ).pack(pady=10)

        content_frame = tk.Frame(frame, bg="#000000")
        content_frame.pack(pady=10)

       
        left_frame = tk.Frame(content_frame, bg="#000000")
        left_frame.grid(row=0, column=0, padx=10, sticky="n")

        tk.Label(
            left_frame,
            text="Cipher Text (Cipher Matrix C)",
            font=("Arial", 12, "bold"),
            fg="#00ffcc",
            bg="#000000"
        ).pack(anchor="w", pady=(0, 5))

        cipher_box_frame = tk.Frame(
            left_frame,
            bg="#111111",
            highlightbackground="#00ffcc",
            highlightthickness=2,
            bd=0
        )
        cipher_box_frame.pack()

        cipher_inner = tk.Frame(cipher_box_frame, bg="#111111")
        cipher_inner.pack(fill="both", expand=True)

        cipher_text_widget = tk.Text(
            cipher_inner,
            wrap="none",
            font=("Courier", 14),
            bg="#111111",
            fg="#00ffcc",
            borderwidth=0
        )
        cipher_text_widget.pack(side="left", fill="both", expand=True)

        cipher_scroll_y = tk.Scrollbar(cipher_inner, orient="vertical", command=cipher_text_widget.yview)
        cipher_scroll_y.pack(side="right", fill="y")
        cipher_text_widget.configure(yscrollcommand=cipher_scroll_y.set)

        cipher_scroll_x = tk.Scrollbar(cipher_box_frame, orient="horizontal", command=cipher_text_widget.xview)
        cipher_scroll_x.pack(side="bottom", fill="x")
        cipher_text_widget.configure(xscrollcommand=cipher_scroll_x.set)

        cipher_text_widget.insert(tk.END, cipher_str)
        cipher_text_widget.configure(state='disabled')

       
        right_frame = tk.Frame(content_frame, bg="#000000")
        right_frame.grid(row=0, column=1, padx=10, sticky="n")

        tk.Label(
            right_frame,
            text="Decrypted Text",
            font=("Arial", 12, "bold"),
            fg="#00ffcc",
            bg="#000000"
        ).pack(anchor="w", pady=(0, 5))

        decrypted_box_frame = tk.Frame(
            right_frame,
            bg="#111111",
            highlightbackground="#00ffcc",
            highlightthickness=2,
            bd=0
        )
        decrypted_box_frame.pack()

        decrypted_inner = tk.Frame(decrypted_box_frame, bg="#111111")
        decrypted_inner.pack(fill="both", expand=True)

        decrypted_text_widget = tk.Text(
            decrypted_inner,
            wrap="word",
            font=("Courier", 14,"bold"),
            bg="#111111",
            fg="#00ffcc",
            borderwidth=0
        )
        decrypted_text_widget.pack(side="left", fill="both", expand=True)

        decrypted_scroll_y = tk.Scrollbar(decrypted_inner, orient="vertical", command=decrypted_text_widget.yview)
        decrypted_scroll_y.pack(side="right", fill="y")
        decrypted_text_widget.configure(yscrollcommand=decrypted_scroll_y.set)

        decrypted_text_widget.insert(tk.END, decrypted_text)
        decrypted_text_widget.configure(state='disabled')

        # === Adaptive box height based on content ===
        frame.update_idletasks()
        cipher_lines = int(cipher_text_widget.index("end-1c").split(".")[0])
        dec_lines = int(decrypted_text_widget.index("end-1c").split(".")[0])
        max_lines = max(cipher_lines, dec_lines)

        min_lines = 4
        max_lines_cap = 20
        height_lines = max(min_lines, min(max_lines, max_lines_cap))

        cipher_text_widget.configure(height=height_lines, width=45)
        decrypted_text_widget.configure(height=height_lines, width=45)

        self._create_btn(frame, "Back", self.show_main_page, width=10).pack(pady=10)

        frame.pack()
        self._redraw_bg()

    # ================== GRAPH PAGE ==================
    def show_graph_page(self):
        if self.adj is None or self.nodes is None:
            messagebox.showerror("Error", "Encrypt text first!")
            return

        self.graph_time = self.drawer.draw_graph(self.adj, self.nodes)

        self._clear_container()
        frame = tk.Frame(self.container, padx=20, pady=20,
                         bg="#000000", highlightthickness=0, bd=0)

        tk.Label(
            frame,
            text="Graph Drawn Successfully",
            font=("Arial", 16, "bold"),
            fg="#00ffcc",
            bg="#000000"
        ).pack(pady=20)

        tk.Label(
            frame,
            text=f"Graph drawing time: {self.graph_time:.6f} seconds",
            font=("Arial", 12),
            fg="#00ffcc",
            bg="#292424"
        ).pack(pady=10)

        self._create_btn(frame, "Back", self.show_main_page, width=10).pack(pady=5)

        frame.pack()
        self._redraw_bg()



def start_main_app():
    AppUI(root)


if __name__ == "__main__":
    root = tk.Tk()
    FrontPage(root, start_main_app)
    root.mainloop()
