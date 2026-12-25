"""ZERO POS Windows desktop starter. Not production-ready; no live transactions."""
import tkinter as tk
from tkinter import ttk, messagebox

APP_TITLE = "ZERO POS"

class ZeroPOS:
    def __init__(self, root):
        self.root = root
        root.title(APP_TITLE)
        root.geometry("1000x650")
        root.minsize(820, 540)
        root.configure(bg="#f4f4f1")
        style = ttk.Style()
        try: style.theme_use("clam")
        except tk.TclError: pass
        style.configure("TFrame", background="#f4f4f1")
        style.configure("TLabel", background="#f4f4f1", foreground="#171717", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 24, "bold"))
        style.configure("TButton", padding=10, font=("Segoe UI", 10))
        outer = ttk.Frame(root, padding=28); outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="ZERO", style="Title.TLabel").pack(anchor="w")
        ttk.Label(outer, text="WINDOWS POINT OF SALE", foreground="#777").pack(anchor="w", pady=(0,24))
        warning = tk.Label(outer, text="開發起始版本｜尚未連接 Firebase 員工登入、商品資料或訂單 API。\n錢包加值、扣款及退款功能尚未開放；請勿用於真實收銀。", bg="#fff3cd", fg="#664d03", justify="left", padx=16, pady=14)
        warning.pack(fill="x", pady=(0,22))
        panel = ttk.LabelFrame(outer, text="功能規劃", padding=18); panel.pack(fill="both", expand=True)
        for item in ["收銀介面（待接商品與訂單 API）", "會員查詢（待接 Firebase Authentication）", "商品管理（待設定員工角色與伺服器端 API）", "錢包交易（安全後端完成前停用）"]:
            ttk.Label(panel, text="•  "+item).pack(anchor="w", pady=9)
        ttk.Button(outer, text="關閉", command=root.destroy).pack(anchor="e", pady=18)

if __name__ == "__main__":
    root = tk.Tk(); ZeroPOS(root); root.mainloop()
