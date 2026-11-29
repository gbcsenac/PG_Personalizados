import tkinter as tk
from tkinter import ttk
# ==========================================
# CORES DO SISTEMA
# ==========================================

CORES = {
    "fundo": "#F7F5F8",
    "superficie": "#FFFFFF",
    "primaria": "#685273",
    "primaria_escura": "#51405B",
    "primaria_clara": "#EAE3EE",
    "texto": "#332D36",
    "texto_secundario": "#756D79",
    "borda": "#DDD5E2",
}


# ==========================================
# FONTES DO SISTEMA
# ==========================================

FONTES = {
    "normal": ("Segoe UI", 10),
    "campo": ("Segoe UI", 10),
    "destaque": ("Segoe UI", 10, "bold"),
    "subtitulo": ("Segoe UI", 12, "bold"),
    "titulo": ("Segoe UI", 16, "bold"),
}


# ==========================================
# APLICAR ESTILOS
# ==========================================

def aplicar_estilos(janela):

    estilo = ttk.Style(janela)

    # Define o tema visual
    try:
        estilo.theme_use("clam")
    except tk.TclError:
        pass

    # Fundo da janela principal
    janela.configure(bg=CORES["fundo"])

    # Estilo geral
    estilo.configure(
        ".",
        font=FONTES["normal"],
        foreground=CORES["texto"]
    )

    # ======================================
    # FRAMES
    # ======================================

    estilo.configure(
        "TFrame",
        background=CORES["fundo"]
    )

    estilo.configure(
        "Card.TFrame",
        background=CORES["superficie"],
        borderwidth=1,
        relief="solid"
    )

    # ======================================
    # LABELS E TÍTULOS
    # ======================================

    estilo.configure(
        "TLabel",
        background=CORES["fundo"],
        foreground=CORES["texto"],
        font=FONTES["normal"]
    )

    estilo.configure(
        "Titulo.TLabel",
        font=FONTES["titulo"],
        foreground=CORES["primaria"]
    )

    estilo.configure(
        "Subtitulo.TLabel",
        font=FONTES["subtitulo"],
        foreground=CORES["primaria"]
    )

    estilo.configure(
        "Campo.TLabel",
        font=FONTES["destaque"],
        foreground=CORES["texto"]
    )

    estilo.configure(
        "Card.TLabel",
        background=CORES["superficie"],
        foreground=CORES["texto"]
    )

    # ======================================
    # BOTÕES
    # ======================================

    estilo.configure(
        "TButton",
        font=FONTES["destaque"],
        padding=(12, 8),
        borderwidth=0
    )

    estilo.map(
        "TButton",
        background=[
            ("pressed", CORES["primaria_escura"]),
            ("active", CORES["primaria_clara"])
        ]
    )

    estilo.configure(
        "Primario.TButton",
        background=CORES["primaria"],
        foreground=CORES["superficie"],
        padding=(14, 9)
    )

    estilo.map(
        "Primario.TButton",
        background=[
            ("pressed", CORES["primaria_escura"]),
            ("active", CORES["primaria_escura"])
        ],
        foreground=[
            ("disabled", CORES["texto_secundario"])
        ]
    )

    estilo.configure(
        "Secundario.TButton",
        background=CORES["primaria_clara"],
        foreground=CORES["primaria"],
        padding=(14, 9)
    )

    # ======================================
    # CAMPOS DE ENTRADA
    # ======================================

    estilo.configure(
        "TEntry",
        font=FONTES["campo"],
        padding=(8, 7),
        fieldbackground=CORES["superficie"],
        foreground=CORES["texto"],
        bordercolor=CORES["borda"]
    )

    estilo.configure(
        "TCombobox",
        font=FONTES["campo"],
        padding=(8, 7),
        fieldbackground=CORES["superficie"],
        foreground=CORES["texto"]
    )

    estilo.map(
        "TCombobox",
        fieldbackground=[
            ("readonly", CORES["superficie"])
        ],
        selectbackground=[
            ("readonly", CORES["primaria_clara"])
        ],
        selectforeground=[
            ("readonly", CORES["texto"])
        ]
    )

    # ======================================
    # ABAS
    # ======================================

    estilo.configure(
        "TNotebook",
        background=CORES["fundo"],
        borderwidth=0
    )

    estilo.configure(
        "TNotebook.Tab",
        font=FONTES["destaque"],
        padding=(16, 9),
        background=CORES["primaria_clara"],
        foreground=CORES["texto"]
    )

    estilo.map(
        "TNotebook.Tab",
        background=[
            ("selected", CORES["superficie"]),
            ("active", CORES["primaria_clara"])
        ],
        foreground=[
            ("selected", CORES["primaria"])
        ]
    )

    # ======================================
    # TABELAS
    # ======================================

    estilo.configure(
        "Treeview",
        background=CORES["superficie"],
        foreground=CORES["texto"],
        fieldbackground=CORES["superficie"],
        rowheight=28,
        font=FONTES["normal"]
    )

    estilo.configure(
        "Treeview.Heading",
        background=CORES["primaria_clara"],
        foreground=CORES["primaria"],
        font=FONTES["destaque"],
        padding=8
    )

    estilo.map(
        "Treeview",
        background=[
            ("selected", CORES["primaria"])
        ],
        foreground=[
            ("selected", CORES["superficie"])
        ]
    )

    return estilo