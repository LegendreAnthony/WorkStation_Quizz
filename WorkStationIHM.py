import tkinter as tk
from PIL import Image, ImageTk
from threading import Thread
import os
import time

class SimulationParameters:
    """Contient toutes les hypothèses de la simulation de production."""
    def __init__(self):
        self.stock_matiere_premiere = 1000
        self.stock_produits_finis = 0
        self.capacite_max_produits_finis = 60
        self.production_par_heure = 5
        self.consommation_par_produit = 2
        self.heures_travail_par_jour = 8
        self.jours_semaine = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]


class ProductionApp:
    def __init__(self, root, params):
        self.root = root
        self.params = params
        self.running = False

        root.title("Simulation de Production")
        root.geometry("700x400")
        root.configure(bg="white")

        # ----- Label principal -----
        self.label_status = tk.Label(root, text="Simulation non démarrée", font=("Arial", 12), bg="white")
        self.label_status.pack(pady=10)

        self.label_jour = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="white")
        self.label_jour.pack()

        self.label_heure = tk.Label(root, text="", font=("Arial", 12), bg="white")
        self.label_heure.pack(pady=5)

        # ----- FRAME PRINCIPALE (grille 3 colonnes) -----
        frame_machine = tk.Frame(root, bg="white")
        frame_machine.pack(pady=20, fill="x")

        frame_machine.columnconfigure(0, weight=1)  # colonne gauche
        frame_machine.columnconfigure(1, weight=2)  # colonne centre
        frame_machine.columnconfigure(2, weight=1)  # colonne droite

        # Colonne gauche : stock MP
        self.label_stock_mp = tk.Label(frame_machine, text="Stock MP : --", fg="blue", font=("Arial", 12), bg="white")
        self.label_stock_mp.grid(row=0, column=0, sticky="e", padx=20)

        # Colonne centre : machine
        image_path = os.path.join(os.path.dirname(__file__), "machine.png")
        if os.path.exists(image_path):
            try:
                img = Image.open(image_path)
                img = img.resize((120, 120))
                self.machine_img = ImageTk.PhotoImage(img)
                self.label_machine = tk.Label(frame_machine, image=self.machine_img, bg="white")
                self.label_machine.image = self.machine_img  # garde une référence
                self.label_machine.grid(row=0, column=1, padx=10)
            except Exception as e:
                print(f"Erreur de chargement de l'image : {e}")
                self.label_machine = tk.Label(frame_machine, text="🛠 Machine", font=("Arial", 14), bg="white")
                self.label_machine.grid(row=0, column=1)
        else:
            print(f"Image non trouvée à : {image_path}")
            self.label_machine = tk.Label(frame_machine, text="🛠 Machine", font=("Arial", 14), bg="white")
            self.label_machine.grid(row=0, column=1)

        # Colonne droite : stock PF
        self.label_stock_pf = tk.Label(frame_machine, text="Stock PF : --", fg="green", font=("Arial", 12), bg="white")
        self.label_stock_pf.grid(row=0, column=2, sticky="w", padx=20)

        # Label d’action (en dessous)
        self.label_action = tk.Label(root, text="", font=("Arial", 10), bg="white")
        self.label_action.pack(pady=10)

        # Boutons
        self.start_button = tk.Button(root, text="▶ Lancer la simulation", command=self.start_simulation)
        self.start_button.pack(pady=10)

        self.stop_button = tk.Button(root, text="⏹ Arrêter", command=self.stop_simulation, state="disabled")
        self.stop_button.pack()

    def start_simulation(self):
        if not self.running:
            self.running = True
            self.label_status.config(text="Simulation en cours...", fg="green")
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            thread = Thread(target=self.run_simulation)
            thread.start()

    def stop_simulation(self):
        self.running = False
        self.label_status.config(text="Simulation arrêtée", fg="red")
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")

    def run_simulation(self):
        heure_cumul = 0
        jour_cumul = 0
        fin_production = False

        for jour in self.params.jours_semaine:
            if not self.running or fin_production:
                break

            self.label_jour.config(text=f"Jour : {jour}")

            for heure in range(10, 10 + self.params.heures_travail_par_jour):
                if not self.running:
                    return

                if (self.params.stock_matiere_premiere >= self.params.consommation_par_produit * self.params.production_par_heure and
                    self.params.stock_produits_finis < self.params.capacite_max_produits_finis):

                    self.params.stock_matiere_premiere -= self.params.consommation_par_produit * self.params.production_par_heure
                    self.params.stock_produits_finis += self.params.production_par_heure
                    heure_cumul += 1

                    self.update_ui(jour, heure, "🛠 Production en cours...")
                    time.sleep(0.3)

                else:
                    cause = "stock MP insuffisant" if self.params.stock_matiere_premiere < self.params.production_par_heure * self.params.consommation_par_produit else "stock PF plein"
                    self.update_ui(jour, heure, f"⚠️ Arrêt de la production ({cause})")
                    fin_production = True
                    break

        self.running = False
        self.label_status.config(text="Simulation terminée ✅", fg="black")
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")

    def update_ui(self, jour, heure, message):
        self.label_heure.config(text=f"Heure : {heure}h")
        self.label_stock_mp.config(text=f"Stock Matière Première : {self.params.stock_matiere_premiere}")
        self.label_stock_pf.config(text=f"Stock Produits Finis : {self.params.stock_produits_finis}")
        self.label_action.config(text=message)
        self.root.update_idletasks()


def main():
    params = SimulationParameters()
    root = tk.Tk()
    app = ProductionApp(root, params)
    root.mainloop()


if __name__ == "__main__":
    main()
