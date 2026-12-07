import os
import serial
import tkinter as tk
from tkinter import messagebox
import firebase_admin
from firebase_admin import credentials, db
from PIL import Image, ImageTk 
 
COR_FUNDO = "#EBE7E7"        
COR_VINHO = "#470D0C"        
COR_DOURADO = "#CBA153"      
COR_CINZA_TEXTO = "#888888"  
COR_VERDE_STATUS = "#2E7D32" 
COR_VERMELHO_STATUS = "#B00020" 


class StatusPill(tk.Canvas):

    def __init__(self, parent, largura, altura, raio, command_click=None):
        super().__init__(parent, width=largura, height=altura, bg=COR_FUNDO, highlightthickness=0)
        
       
        self.round_rectangle(0, 0, largura, altura, raio, fill="#D1CFCF", outline="")
        self.round_rectangle(1, 1, largura-1, altura-1, raio-1, fill="#FFFFFF", outline="")
        
       
        self.id_dot = self.create_text(25, altura/2, text="●", fill=COR_VERMELHO_STATUS, font=("Segoe UI", 12))
        self.id_text = self.create_text(largura/2 + 8, altura/2, text="Desconectado", fill=COR_VINHO, font=("Segoe UI", 10, "bold"))
        
        if command_click:
            self.bind("<Button-1>", command_click)
            self.config(cursor="hand2")

    def round_rectangle(self, x1, y1, x2, y2, r, **kwargs):
        pontos = (
            x1+r, y1, x1+r, y1, x2-r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y1+r, x2, y2-r, x2, y2-r,
            x2, y2, x2-r, y2, x2-r, y2, x1+r, y2, x1+r, y2, x1, y2, x1, y2-r, x1, y2-r, x1, y1+r,
            x1, y1+r, x1, y1
        )
        return self.create_polygon(pontos, **kwargs, smooth=True)

    def set_status(self, conectado):
        if conectado:
            self.itemconfig(self.id_dot, fill=COR_VERDE_STATUS)
            self.itemconfig(self.id_text, text="Conectado")
        else:
            self.itemconfig(self.id_dot, fill=COR_VERMELHO_STATUS)
            self.itemconfig(self.id_text, text="Desconectado")

class BotaoArredondado(tk.Canvas):
    def __init__(self, parent, largura, altura, raio, cor_fundo, cor_texto, texto, font, cor_borda=None, esp_borda=0, command_press=None, command_release=None):
        super().__init__(parent, width=largura, height=altura, bg=COR_FUNDO, highlightthickness=0)
        self.command_press = command_press
        self.command_release = command_release
        self.cor_fundo = cor_fundo
        self.cor_texto = cor_texto
        self.estado = tk.DISABLED
        
        # Desenha Borda e Fundo
        if cor_borda and esp_borda > 0:
            self.id_borda = self.round_rectangle(0, 0, largura, altura, raio, fill=cor_borda, outline="")
            self.id_rect = self.round_rectangle(esp_borda, esp_borda, largura-esp_borda, altura-esp_borda, raio-esp_borda, fill="#A9A9A9", outline="")
        else:
            self.id_borda = None
            self.id_rect = self.round_rectangle(0, 0, largura, altura, raio, fill="#A9A9A9", outline="")
            
        self.id_text = self.create_text(largura/2, altura/2, text=texto, fill="#888888", font=font)
        
        self.bind("<ButtonPress-1>", self.on_press)
        self.bind("<ButtonRelease-1>", self.on_release)
        
    def round_rectangle(self, x1, y1, x2, y2, r, **kwargs):
        pontos = (
            x1+r, y1, x1+r, y1, x2-r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y1+r, x2, y2-r, x2, y2-r,
            x2, y2, x2-r, y2, x2-r, y2, x1+r, y2, x1+r, y2, x1, y2, x1, y2-r, x1, y2-r, x1, y1+r,
            x1, y1+r, x1, y1
        )
        return self.create_polygon(pontos, **kwargs, smooth=True)

    def set_state(self, state):
        self.estado = state
        if state == tk.NORMAL:
            self.itemconfig(self.id_rect, fill=self.cor_fundo)
            self.itemconfig(self.id_text, fill=self.cor_texto)
            self.config(cursor="hand2")
        else:
            self.itemconfig(self.id_rect, fill="#A9A9A9") 
            self.itemconfig(self.id_text, fill="#888888")
            self.config(cursor="")

    def on_press(self, event):
        if self.estado == tk.NORMAL:
            self.itemconfig(self.id_rect, fill="#330909") 
            if self.command_press:
                self.command_press(event)

    def on_release(self, event):

      if self.estado == tk.NORMAL:
            
            self.itemconfig(self.id_rect, fill=self.cor_fundo) 
            if self.command_release:
                self.command_release(event)


class ElevadorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Controlo NXT - Elevador")
        self.root.geometry("380x620")
        self.root.resizable(False, False)
        self.root.configure(bg=COR_FUNDO)
        self.root.attributes('-topmost', True)
        
        self.nxt = None
        self.conectado = False

        try:
            pasta_atual = os.path.dirname(os.path.abspath(__file__))
            caminho_normal = os.path.join(pasta_atual, "ondas.png").replace("\\", "/")
            caminho_duplo = os.path.join