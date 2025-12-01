import time

class Tamagotchi:
    """
    Simula um pet virtual (Tamagotchi) com atributos e métodos de interação.
    Inclui os atributos (Vida, Energia, Fome) e métodos (Dormir, Comer, Beber Água)
    padrões, mais 3 novos atributos (Felicidade, Limpeza, Humor) e 3 novos métodos
    (Brincar, Tomar Banho, Verificar Status).
    """
    def __init__(self, nome="Novo Pet"):
        self.nome = nome
        self.vida = 100  
        self.energia = 100
        self.fome = 0    
        self.felicidade = 80
        self.limpeza = 100  
        self.humor = "Neutro"

        self.esta_vivo = True
        print(f"🎉 O Tamagotchi '{self.nome}' nasceu! Cuide bem dele.")
        self.atualizar_humor()

    def passar_tempo(self, horas=1):
        """Simula a passagem do tempo e o decaimento natural dos atributos."""
        if not self.esta_vivo:
            return

        print(f"\n⏳ {self.nome} passou {horas} hora(s)...")

        self.fome = min(100, self.fome + (10 * horas))
        self.energia = max(0, self.energia - (15 * horas))
        self.felicidade = max(0, self.felicidade - (5 * horas))
        self.limpeza = max(0, self.limpeza - (7 * horas))

        self.verificar_condicao()
        self.atualizar_humor()

    def atualizar_humor(self):
        """Define o humor do pet com base em seus atributos."""
        if self.vida <= 20 or self.energia <= 20 or self.fome >= 80:
            self.humor = "Triste"
        elif self.felicidade >= 90 and self.limpeza >= 90:
            self.humor = "Radiante"
        elif self.felicidade >= 60:
            self.humor = "Feliz"
        elif self.limpeza <= 30:
            self.humor = "Sujo e Irritado"
        else:
            self.humor = "Neutro"

    def verificar_condicao(self):
        """Verifica a condição de vida do pet."""

        if self.fome >= 90 and self.energia <= 10:
            self.vida = max(0, self.vida - 15)

        elif self.fome >= 80 or self.energia <= 20 or self.limpeza <= 20:
            self.felicidade = max(0, self.felicidade - 10)

        if self.vida <= 0:
            self.esta_vivo = False
            print(f"💀 Infelizmente, o Tamagotchi '{self.nome}' faleceu por negligência. Fim do jogo.")
        elif self.vida < 50:
            print(f"⚠️ A vida de {self.nome} está baixa ({self.vida}%). Ele precisa de cuidados urgentes!")

    def dormir(self, horas=6):
        """Permite ao pet recuperar energia e vida."""
        if not self.esta_vivo: return
        print(f"😴 {self.nome} foi dormir por {horas} horas...")
        self.energia = min(100, self.energia + (40 * horas))
        self.vida = min(100, self.vida + (5 * horas))
        self.fome = min(100, self.fome + (10 * horas))
        self.passar_tempo(horas)
        print(f"✨ {self.nome} acordou! Energia: {self.energia}")

    def comer(self):
        """Diminui a fome do pet e aumenta a felicidade."""
        if not self.esta_vivo: return
        if self.fome == 0:
            print(f"🚫 {self.nome} não está com fome agora. Fome: 0%")
            return
        
        print(f"🍔 {self.nome} está comendo uma refeição deliciosa.")
        self.fome = max(0, self.fome - 50)
        self.energia = min(100, self.energia + 5)
        self.felicidade = min(100, self.felicidade + 20)
        self.passar_tempo(0.5)
        print(f"😋 {self.nome} está satisfeito. Fome atual: {self.fome}%")

    def beber_agua(self):
        """Melhora a vida e energia do pet."""
        if not self.esta_vivo: return
        print(f"💧 {self.nome} está bebendo água fresca.")
        self.vida = min(100, self.vida + 5)
        self.energia = min(100, self.energia + 10)
        self.passar_tempo(0.2)
        print(f" rejuvenated {self.nome} está revigorado.")

    def brincar(self):
        """Aumenta drasticamente a felicidade, mas consome energia."""
        if not self.esta_vivo: return
        if self.energia < 30:
            print(f"💤 {self.nome} está muito cansado para brincar. Energia: {self.energia}%")
            return
        
        print(f"🎾 {self.nome} está brincando e se divertindo muito!")
        self.felicidade = min(100, self.felicidade + 35)
        self.energia = max(0, self.energia - 30)
        self.fome = min(100, self.fome + 15) 
        self.passar_tempo(1)
        print(f"😄 {self.nome} terminou de brincar. Felicidade: {self.felicidade}%. Energia: {self.energia}%")

    def tomar_banho(self):
        """Restaura o nível de limpeza e aumenta a felicidade."""
        if not self.esta_vivo: return
        if self.limpeza == 100:
            print(f"🚿 {self.nome} já está limpo! Limpeza: 100%")
            return

        print(f"🛁 {self.nome} está tomando um banho relaxante.")
        self.limpeza = min(100, self.limpeza + 60)
        self.felicidade = min(100, self.felicidade + 15)
        self.passar_tempo(0.5)
        print(f"🧼 {self.nome} está cheiroso e feliz. Limpeza: {self.limpeza}%")

    def verificar_status(self):
        """Exibe todos os atributos atuais do Tamagotchi de forma organizada."""
        print("\n" + "="*40)
        print(f"STATUS DO TAMAGOTCHI: {self.nome}")
        print("="*40)
        if not self.esta_vivo:
            print("STATUS: FALECIDO 💀")
        else:
            print(f"Humor Atual: {self.humor} (🌟)")
            print("-" * 40)
            print(f"❤️ Vida:        {self.vida:3d}/100")
            print(f"⚡ Energia:     {self.energia:3d}/100")
            print(f"🍽️ Fome:        {self.fome:3d}/100")
            print(f"😊 Felicidade:  {self.felicidade:3d}/100")
            print(f"🧼 Limpeza:     {self.limpeza:3d}/100")
        print("="*40 + "\n")

if __name__ == "__main__":
    pet = Tamagotchi("Pixel")
    pet.verificar_status()

    pet.brincar() 
    pet.verificar_status()

    pet.passar_tempo(horas=8) 

    pet.comer()
    pet.verificar_status()

    pet.passar_tempo(horas=12) 
    pet.verificar_status()

    pet.tomar_banho()

    pet.dormir(4)
    pet.verificar_status()

    pet.passar_tempo(horas=30)
    pet.verificar_status()

    pet.comer()