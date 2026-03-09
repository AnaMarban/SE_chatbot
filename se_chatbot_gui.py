from __future__ import annotations
import json
import os
import re
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List, Optional, Tuple

KB_FILE = "conocimiento.json"
USER_KB_FILE = "kb_usuario.json"


def norm(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text


def load_json(path: str) -> Dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: str, data: Dict) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_kb() -> List[Dict]:
    if not os.path.exists(KB_FILE):
        raise FileNotFoundError(f"No se encontró {KB_FILE}.")
    data = load_json(KB_FILE)
    intents = data.get("intents", [])
    if not isinstance(intents, list):
        raise ValueError("El archivo conocimiento.json debe tener una lista 'intents'.")
    return intents


def load_user_kb() -> Dict[str, str]:
    if not os.path.exists(USER_KB_FILE):
        return {}
    try:
        data = load_json(USER_KB_FILE)
        if isinstance(data, dict):
            return {str(k): str(v) for k, v in data.items()}
        return {}
    except Exception:
        return {}


def match_intent(user_text: str, intents: List[Dict]) -> Tuple[Optional[Dict], List[str]]:
    t = norm(user_text)
    hits: List[Tuple[int, Dict, str]] = []
    for intent in intents:
        patterns = intent.get("patterns", [])
        if not isinstance(patterns, list):
            continue
        for p in patterns:
            pn = norm(str(p))
            if pn and pn in t:
                hits.append((len(pn), intent, p))
    if not hits:
        return None, []
    hits.sort(key=lambda x: x[0], reverse=True)
    best = hits[0][1]
    return best, [hits[0][2]]


class ChatView(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)

        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.scroll = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scroll.set)

        self.inner = ttk.Frame(self.canvas)
        self.inner_id = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scroll.pack(side="right", fill="y")

        self.inner.bind("<Configure>", self._on_configure)
        self.canvas.bind("<Configure>", self._on_canvas_resize)

        self._bubble_font = ("Segoe UI", 10)

        self._bg = "#81A7EE"       # fondo 
        self._user_bg = "#DCF8C6"  # burbuja usuario
        self._bot_bg = "#FFFFFF"   # burbuja bot

        self.canvas.configure(background=self._bg)
        self.inner.configure(style="Inner.TFrame")

        style = ttk.Style()
        style.configure("Inner.TFrame", background=self._bg)

    def _on_configure(self, _event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        self.canvas.yview_moveto(1.0)

    def _on_canvas_resize(self, event):
        self.canvas.itemconfigure(self.inner_id, width=event.width)

    def add_bubble(self, who: str, text: str):
        is_user = (who == "Tú")
        bubble_bg = self._user_bg if is_user else self._bot_bg
        side = "e" if is_user else "w"
        pad_left = 80 if is_user else 10
        pad_right = 10 if is_user else 80

        row = ttk.Frame(self.inner, style="Inner.TFrame")
        row.pack(fill="x", padx=10, pady=6)

        bubble = tk.Frame(row, bg=bubble_bg, bd=0)
        bubble.pack(anchor=side, padx=(pad_left, pad_right))

        lbl = tk.Label(
            bubble,
            text=text,
            bg=bubble_bg,
            fg="#111",
            font=self._bubble_font,
            justify="left",
            wraplength=560,
            padx=12,
            pady=8
        )
        lbl.pack()

        self.update_idletasks()
        self.canvas.yview_moveto(1.0)


class SEChatbotGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Chatbot SE (estilo chat)")
        self.geometry("920x620")
        self.minsize(720, 520)

        self.intents = load_kb()
        self.user_kb = load_user_kb()
        self.pending_question_key: Optional[str] = None

        self._build_ui()
        self._boot()

    def _build_ui(self):
        root = ttk.Frame(self, padding=10)
        root.pack(fill="both", expand=True)

        header = ttk.Frame(root)
        header.pack(fill="x")

        ttk.Label(header, text="Sistema Experto de Estudio", font=("Segoe UI", 12, "bold")).pack(side="left")

        self.chat = ChatView(root)
        self.chat.pack(fill="both", expand=True, pady=(10, 10))

        bottom = ttk.Frame(root)
        bottom.pack(fill="x")

        self.entry = ttk.Entry(bottom)
        self.entry.pack(side="left", fill="x", expand=True)
        self.entry.bind("<Return>", lambda e: self.on_send())

        ttk.Button(bottom, text="Enviar", command=self.on_send).pack(side="left", padx=(10, 0))
        ttk.Button(bottom, text="Limpiar", command=self.on_clear).pack(side="left", padx=(10, 0))

    def _boot(self):
        self.chat.add_bubble("SE", "Hola.")
        self.chat.add_bubble("SE", "Pregúntame cualquier cosa")
        self.chat.add_bubble("SE", "Si no tengo una respuesta, te pido que me enseñes para la proxima vez")

    def on_clear(self):
        self.destroy()
        # Reinicio limpio
        app = SEChatbotGUI()
        app.mainloop()

    def on_send(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self.chat.add_bubble("Tú", text)

        if self.pending_question_key is not None:
            self._learn_answer(text)
            return

        key = norm(text)
        if key in self.user_kb:
            self.chat.add_bubble("SE", self.user_kb[key])
            return

        intent, reasons = match_intent(text, self.intents)
        if intent is None:
            self.pending_question_key = key
            self.chat.add_bubble("SE", "No tengo esa respuesta. Escríbela como te gustaría guardarla:")
            return

        ans = str(intent.get("answer", ""))
        if reasons:
            ans += f"\n\nCoincidencia: '{reasons[0]}'"
        self.chat.add_bubble("SE", ans)

    def _learn_answer(self, answer_text: str):
        q = self.pending_question_key
        self.pending_question_key = None
        if not q:
            self.chat.add_bubble("SE", "No pude guardar eso.")
            return

        self.user_kb[q] = answer_text.strip()
        save_json(USER_KB_FILE, self.user_kb)
        self.chat.add_bubble("SE", "Listo. Ya lo guardé para futuras preguntas.")


def main():
    try:
        app = SEChatbotGUI()
        app.mainloop()
    except Exception as e:
        messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    main()