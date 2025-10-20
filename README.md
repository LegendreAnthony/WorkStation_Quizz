# 🏭 WorkStation IHM — Simulation de production en Python

Une interface graphique simple développée en **Python + Tkinter**, simulant un poste de production industriel.  
Elle affiche la **consommation de matière première (MP)**, la **production de produit fini (PF)** et la **machine en activité** avec un léger délai entre chaque cycle.

---

## 🚀 Fonctionnalités

- Interface visuelle en Tkinter  
- Affichage temps réel :
  - Stock de matière première (à gauche)
  - Machine au centre (image ou icône)
  - Stock de produit fini (à droite)
- Délai entre cycles (0,5 seconde)
- Animation du processus de production
- Simulation indépendante via thread (interface non bloquée)

---

## 🖥️ Aperçu

<img width="702" height="432" alt="Capture d’écran 2025-10-20 161823" src="https://github.com/user-attachments/assets/c1f8f229-db75-400c-b6b8-637eb4c8850b" />
<img width="706" height="435" alt="Capture d’écran 2025-10-20 162615" src="https://github.com/user-attachments/assets/ce07ff96-b061-46a0-9e71-114c0def07c0" />

## ⚙️ Installation

### 1️⃣ Cloner le dépôt

```bash
git clone https://github.com/<ton-utilisateur>/WorkStationIHM.git
cd WorkStationIHM
```

### 2️⃣ Installer les dépendances
```bash
pip install pillow

```
### 3️⃣ Lancer le programme
```bash
python WorkStationIHM.py

```
## 📂 Arborescence du projet
```bash
WorkStationIHM/
│
├── WorkStationIHM.py       # Script principal
├── machine.png             # Image de la machine (centrée dans l'IHM)
├── README.md               # Ce fichier
└── requirements.txt        # (optionnel)
```

## 🧩 Personnalisation

Vous pouvez facilement adapter le code :
- Modifier les délais de production (time.sleep(0.5))
- Changer les hypothèse de départ dans la class SimulationParameters (exemple : stocks initiaux)
- Remplacer machine.png par une autre image
- Ajouter des graphes de production avec matplotlib ou ttk.Progressbar

  
## 🧠 Technologies utilisées
- Python 3.10+
- Tkinter (interface graphique)
- Pillow (gestion des images)
- Threading (simulation fluide sans bloquer l’IHM)
  
## 🤝 Contribution
Les contributions sont les bienvenues !
Pour proposer une amélioration :

1. Fork le dépôt

2. Crée une branche :
```bash
git checkout -b feature/ma-feature
```

3. Commit tes modifications :
```bash
git commit -m "Ajout de ma feature"
```

4. Push ta branche :
```bash
git push origin feature/ma-feature
```

5. Ouvre une Pull Request 🚀


## 📝 Licence
Ce projet est sous licence MIT — libre à l’utilisation et à la modification.
