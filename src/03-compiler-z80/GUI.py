# Team 1 - Subject: Compilers
# Members:
# 1. Cano Nieto Carlos Arturo
# 2. Cortes Bolaños Luis Angel
# 3. Martinez Garcia Luis Angel
# 4. Rodriguez Jaramillo Alejandro
# 5. Urbano Meza Joseph Gael

import ttkbootstrap as ttk
import subprocess
import os
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# Required Modules (Lexer, Parser, Assembler)
import LEX_C
import PARSER_C
import Asm_Obj


class CodeAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Team 1 - Compiler")
        self.root.geometry("1050x650")

        try:
            self.root.iconphoto(False, ImageTk.PhotoImage(file="escudo-fi.png"))
        except:
            pass

        # Minimal dark theme
        self.style = ttk.Style("flatly")
        self.root.configure(bg="#0d1117")

        # ===============================
        # HEADER (minimalist)
        # ===============================
        header = ttk.Frame(self.root, padding=10)
        header.pack(fill=X)

        try:
            img = Image.open("escudo-fi.png")
            img = img.resize((60, 60), Image.LANCZOS)
            self.logo = ImageTk.PhotoImage(img)
            ttk.Label(header, image=self.logo).pack(side=LEFT, padx=10)
        except:
            ttk.Label(header, text="[logo not found]", bootstyle="danger").pack(side=LEFT, padx=10)

        ttk.Label(
            header,
            text="Final Project – Compiler Design",
            font=("Segoe UI", 20, "bold"),
            foreground="black",
            background="#ffffff"
        ).pack(side=LEFT, padx=15)

        # ===============================
        # MAIN BODY
        # ===============================
        body = ttk.Frame(self.root, padding=10)
        body.pack(fill=BOTH, expand=True)

        # ===============================
        # INPUT PANEL
        # ===============================
        left_frame = ttk.Frame(body, padding=10)
        left_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        ttk.Label(left_frame, text="Source Code 🧑‍💻", font=("Segoe UI", 12, "bold")).pack(anchor="w")

        self.text_area_input = ttk.Text(left_frame, height=15, font=("Consolas", 12))
        self.text_area_input.pack(fill=BOTH, expand=True, pady=(5, 10))

        default_code = """int main(){
    int x;
    x = 10 * 2 + 1;
    if (x>10){
        printf("x is greater than 10");
    }else{
        printf("x is less than 10");
    }
}"""
        self.text_area_input.insert("1.0", default_code)

        # ===============================
        # OUTPUT PANEL
        # ===============================
        right_frame = ttk.Frame(body, padding=10)
        right_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        ttk.Label(right_frame, text="Analysis Output 🖱️", font=("Segoe UI", 12, "bold")).pack(anchor="w")

        self.text_area_output = ttk.Text(right_frame, height=12, font=("Consolas", 12), state="disabled")
        self.text_area_output.pack(fill=BOTH, expand=True, pady=(5, 10))

        # ===============================
        # BOTTOM MINIMAL BUTTON BAR
        # ===============================
        bottom_bar = ttk.Frame(self.root, padding=10)
        bottom_bar.pack(fill=X, side=BOTTOM)

        ttk.Button(bottom_bar, text="Load File", bootstyle="secondary-outline", command=self.load_file).pack(side=LEFT, padx=10)
        ttk.Button(bottom_bar, text="LEXER", bootstyle="info-outline", command=self.analyze).pack(side=LEFT, padx=10)
        ttk.Button(bottom_bar, text="PARSER", bootstyle="warning-outline", command=self.parse).pack(side=LEFT, padx=10)
        ttk.Button(bottom_bar, text="Generate HEX", bootstyle="danger-outline", command=self.Hex).pack(side=LEFT, padx=10)
        ttk.Button(bottom_bar, text="Clear Output", bootstyle="secondary", command=self.clear_output).pack(side=LEFT, padx=10)

        # Theme selector
        ttk.Label(bottom_bar, text="Theme:", foreground="white", background="#0d1117").pack(side=LEFT, padx=10)

        self.themes = ["flatly", "darkly", "solar", "superhero", "morph"]
        self.theme_combobox = ttk.Combobox(bottom_bar, values=self.themes, state="readonly")
        self.theme_combobox.set("darkly")
        self.theme_combobox.pack(side=LEFT, padx=5)

        ttk.Button(bottom_bar, text="Apply", bootstyle="secondary", command=self.change_theme).pack(side=LEFT, padx=10)

    # ===================================================================
    # FUNCTIONALITY
    # ===================================================================

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Code Files", "*.txt")])
        if file_path:
            with open(file_path, "r", encoding="utf-8") as file:
                self.text_area_input.delete("1.0", "end")
                self.text_area_input.insert("end", file.read())

    def change_theme(self):
        new_theme = self.theme_combobox.get()
        self.style = ttk.Style(new_theme)

    def clear_output(self):
        self.text_area_output.config(state="normal")
        self.text_area_output.delete("1.0", "end")
        self.text_area_output.config(state="disabled")

    def analyze(self):
        code_content = self.text_area_input.get("1.0", "end").strip()
        if not code_content:
            messagebox.showwarning("Warning", "No code to analyze.")
            return

        analysis_result = LEX_C.analyze_code(code_content)

        self.text_area_output.config(state="normal")
        self.text_area_output.delete("1.0", "end")
        self.text_area_output.insert("end", analysis_result)
        self.text_area_output.config(state="disabled")

    def parse(self):
        code_content = self.text_area_input.get("1.0", "end").strip()
        if not code_content:
            messagebox.showwarning("Warning", "No code to analyze.")
            return

        parse_result = PARSER_C.parse_code(code_content)

        self.text_area_output.config(state="normal")
        self.text_area_output.delete("1.0", "end")
        self.text_area_output.insert("end", parse_result)
        self.text_area_output.config(state="disabled")

        if parse_result != "SYNTAX ERROR\nCould not generate parse tree.\n":
            img_path = "arbol_sintactico.png"
            if os.path.exists(img_path):
                try:
                    self.img_window = ttk.Toplevel(self.root)
                    self.img_window.title("Parse Tree")

                    img = Image.open(img_path).resize((800, 600), Image.LANCZOS)
                    photo = ImageTk.PhotoImage(img)

                    label = ttk.Label(self.img_window, image=photo)
                    label.image = photo
                    label.pack(padx=10, pady=10)

                    ttk.Button(self.img_window, text="Close", command=self.img_window.destroy).pack(pady=5)
                except:
                    messagebox.showerror("Error", "Could not display parse tree image.")
            if os.path.exists("codigo.asm"):
                messagebox.showinfo("Success", "File 'codigo.asm' generated successfully.")
        else:
            from PARSER_C import erroresPAR
            self.text_area_output.insert("end", "\n".join(erroresPAR))

    def Hex(self):
        asm_file = "codigo.asm"
        hex_file = "codigo.hex"

        if not os.path.exists(asm_file):
            messagebox.showerror("Error", "You must generate ASM first using the PARSER.")
            return

        with open(asm_file, "r") as f:
            contenido = f.read()

        try:
            obj_code = Asm_Obj.assemble(contenido.splitlines())
            with open(hex_file, "w") as f:
                for line in obj_code:
                    f.write(line + "\n")
            messagebox.showinfo("Success", f"File {hex_file} generated successfully.")
        except Exception as e:
            messagebox.showerror("Error", f"HEX generation failed: {str(e)}")


if __name__ == "__main__":
    root = ttk.Window()
    CodeAnalyzerApp(root)
    root.mainloop()
