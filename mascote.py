import os
import threading
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS
import pygame

class AppBoasVindas:
    def __init__(self, root):
        self.root = root
        self.root.title("Falamigo - Bem-vindo!")
        self.root.geometry("500x550")  # CORRIGIDO: 500x550 (não 500://550)
        self.root.configure(bg="#F0F0F0")
        self.root.resizable(False, False)  # Impede redimensionamento

        # Frame central para organizar elementos
        self.frame = tk.Frame(root, bg="#F0F0F0")
        self.frame.pack(expand=True, fill="both")

        # 1. Carregar e redimensionar a imagem do mascote
        # IMPORTANTE: Verifique o nome real do arquivo!
        # Se o arquivo se chama "mascote.jpeg.jpeg", use esse nome
        caminho_imagem = "mascote.jpeg.jpeg"  # Ajuste conforme o nome real do arquivo
        
        try:
            img_original = Image.open(caminho_imagem)
            # Redimensiona mantendo a qualidade (350x350 pixels)
            img_redimensionada = img_original.resize((350, 350), Image.Resampling.LANCZOS)
            self.foto_mascote = ImageTk.PhotoImage(img_redimensionada)
            
            # Label para mostrar a imagem
            self.label_imagem = tk.Label(self.frame, image=self.foto_mascote, bg="#F0F0F0")
            self.label_imagem.pack(pady=20)
        except Exception as e:
            print(f"Erro ao carregar a imagem: {e}")
            self.label_erro = tk.Label(
                self.frame, 
                text="[Mascote não encontrado]\nVerifique o nome do arquivo", 
                bg="#F0F0F0", 
                fg="red",
                font=("Helvetica", 12)
            )
            self.label_erro.pack(pady=50)

        # 2. Texto de boas-vindas abaixo da imagem
        self.label_texto = tk.Label(
            self.frame, 
            text="Seja bem-vindo!", 
            font=("Helvetica", 24, "bold"), 
            bg="#F0F0F0", 
            fg="#2C3E50"
        )
        self.label_texto.pack(pady=10)

        # 3. Botão para repetir a fala (opcional, mas útil)
        self.botao_repetir = tk.Button(
            self.frame,
            text="🔊 Ouvir novamente",
            font=("Helvetica", 12),
            bg="#3498DB",
            fg="white",
            activebackground="#2980B9",
            cursor="hand2",
            command=lambda: self.tocar_fala("Seja bem-vindo!")
        )
        self.botao_repetir.pack(pady=10)

        # 4. Botão para continuar para o app principal
        self.botao_continuar = tk.Button(
            self.frame,
            text="Continuar →",
            font=("Helvetica", 14, "bold"),
            bg="#27AE60",
            fg="white",
            activebackground="#1E8449",
            cursor="hand2",
            command=self.abrir_app_principal
        )
        self.botao_continuar.pack(pady=20)

        # 5. Disparar a fala em uma Thread separada assim que a interface carregar
        self.root.after(500, self.iniciar_fala_boas_vindas)

    def iniciar_fala_boas_vindas(self):
        """Inicia a fala de boas-vindas em thread separada"""
        thread_fala = threading.Thread(target=self.tocar_fala, args=("Seja bem-vindo!",))
        thread_fala.daemon = True
        thread_fala.start()

    def tocar_fala(self, texto):
        """Gera e toca o áudio do texto"""
        arquivo_audio = "boas_vindas.mp3"
        
        # Gera o arquivo de áudio se ele não existir
        if not os.path.exists(arquivo_audio):
            try:
                tts = gTTS(text=texto, lang='pt', slow=False)
                tts.save(arquivo_audio)
                print(f"Áudio gerado: {arquivo_audio}")
            except Exception as e:
                print(f"Erro ao conectar com gTTS: {e}")
                return

        # Inicializa e toca o áudio usando o Pygame
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            pygame.mixer.music.load(arquivo_audio)
            pygame.mixer.music.play()
        except Exception as e:
            print(f"Erro ao reproduzir áudio: {e}")

    def abrir_app_principal(self):
        """Fecha a tela de boas-vindas e abre o app principal"""
        # Aqui você pode chamar a próxima tela do Falamigo
        print("Abrindo app principal...")
        # Exemplo: importar e abrir a próxima tela
        # self.root.destroy()
        # app_principal = AppPrincipal()
        pass

# Inicialização do aplicativo
if __name__ == "__main__":
    root = tk.Tk()
    app = AppBoasVindas(root)
    root.mainloop()
