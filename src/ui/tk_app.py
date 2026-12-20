import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from src.core.cards import CARTES
from src.core.models import (
    ErreurConfiguration,
    valider_nombre_joueurs,
    valider_pseudos,
)
from src.core.rules import verifier_tour
from src.persistence.backlog_io import ErreurBacklog, charger_backlog
from src.persistence.export_io import exporter_estimations
from src.persistence.save_io import (
    ErreurSauvegarde,
    charger_partie,
    sauvegarder_partie,
)

# ---------- thème ----------
BG = "#F4F6FB"
CARTE = "#FFFFFF"
BORD = "#E5E7EB"
PRIMAIRE = "#4F46E5"
PRIMAIRE_SURVOL = "#4338CA"
SECONDAIRE = "#E5E7EB"
SECONDAIRE_SURVOL = "#D1D5DB"
TEXTE = "#1F2937"
GRIS = "#6B7280"
VERT = "#16A34A"
ORANGE = "#D97706"
ROUGE = "#DC2626"

POLICE = ("Segoe UI", 11)
POLICE_GRAS = ("Segoe UI", 11, "bold")
POLICE_TITRE = ("Segoe UI", 20, "bold")
POLICE_SOUS_TITRE = ("Segoe UI", 15, "bold")
POLICE_CARTE = ("Segoe UI", 18, "bold")


def bouton(parent, texte, commande, primaire=True, font=POLICE_GRAS, **options):
    fond = PRIMAIRE if primaire else SECONDAIRE
    survol = PRIMAIRE_SURVOL if primaire else SECONDAIRE_SURVOL
    couleur = "white" if primaire else TEXTE
    b = tk.Button(parent, text=texte, command=commande, bg=fond, fg=couleur,
                  activebackground=survol, activeforeground=couleur, relief="flat",
                  bd=0, cursor="hand2", font=font, padx=14, pady=8, **options)
    b.bind("<Enter>", lambda e: b.config(bg=survol))
    b.bind("<Leave>", lambda e: b.config(bg=fond))
    return b


def champ(parent, largeur=22):
    return tk.Entry(parent, font=POLICE, relief="flat", width=largeur,
                    highlightthickness=1, highlightbackground=BORD,
                    highlightcolor=PRIMAIRE)


def panneau(parent):
    return tk.Frame(parent, bg=CARTE, highlightthickness=1,
                    highlightbackground=BORD, padx=24, pady=18)


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Planning Poker")
        self.geometry("760x680")
        self.minsize(640, 600)
        self.configure(bg=BG)

        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Barre.Horizontal.TProgressbar", troughcolor=BORD,
                        background=PRIMAIRE, thickness=8, borderwidth=0)

        bandeau = tk.Frame(self, bg=PRIMAIRE)
        bandeau.pack(fill="x")
        tk.Label(bandeau, text="Planning Poker", bg=PRIMAIRE, fg="white",
                 font=POLICE_TITRE, pady=12).pack()

        self.ecran = None
        self.reinitialiser()
        self.afficher_config()

    # ---------- état de la partie ----------
    def reinitialiser(self):
        self.pseudos = []
        self.regle = "stricte"
        self.projet = ""
        self.fonctionnalites = []
        self.index = 0
        self.tour = 1
        self.votes = []
        self.estimations = {}

    def changer_ecran(self):
        if self.ecran is not None:
            self.ecran.destroy()
        self.ecran = tk.Frame(self, bg=BG, padx=30, pady=20)
        self.ecran.pack(fill="both", expand=True)
        return self.ecran

    # ---------- écran 1 : configuration ----------
    def afficher_config(self):
        f = self.changer_ecran()
        tk.Label(f, text="Configuration de la partie", bg=BG, fg=TEXTE,
                 font=POLICE_SOUS_TITRE).pack(anchor="w", pady=(0, 10))
        p = panneau(f)
        p.pack(fill="x")

        ligne = tk.Frame(p, bg=CARTE)
        ligne.pack(fill="x", pady=6)
        tk.Label(ligne, text="Nombre de joueurs", bg=CARTE, fg=TEXTE, font=POLICE,
                 width=18, anchor="w").pack(side="left")
        self.spin = tk.Spinbox(ligne, from_=2, to=10, width=4, font=POLICE,
                               relief="flat", highlightthickness=1,
                               highlightbackground=BORD, highlightcolor=PRIMAIRE)
        self.spin.pack(side="left", padx=6)
        bouton(ligne, "Saisir les pseudos", self.creer_champs_pseudos,
               primaire=False, font=POLICE).pack(side="left", padx=6)

        self.cadre_pseudos = tk.Frame(p, bg=CARTE)
        self.cadre_pseudos.pack(fill="x", pady=4)
        self.champs = []

        ligne = tk.Frame(p, bg=CARTE)
        ligne.pack(fill="x", pady=6)
        tk.Label(ligne, text="Règle de validation", bg=CARTE, fg=TEXTE, font=POLICE,
                 width=18, anchor="w").pack(side="left")
        self.combo = ttk.Combobox(ligne, values=["stricte", "mediane"],
                                  state="readonly", width=12, font=POLICE)
        self.combo.set("stricte")
        self.combo.pack(side="left", padx=6)

        ligne = tk.Frame(p, bg=CARTE)
        ligne.pack(fill="x", pady=6)
        tk.Label(ligne, text="Backlog JSON", bg=CARTE, fg=TEXTE, font=POLICE,
                 width=18, anchor="w").pack(side="left")
        self.chemin = champ(ligne, 26)
        self.chemin.insert(0, "exemples/backlog.json")
        self.chemin.pack(side="left", padx=6)
        bouton(ligne, "Parcourir", self.parcourir, primaire=False,
               font=POLICE).pack(side="left")

        bouton(f, "Démarrer la partie", self.demarrer).pack(pady=(18, 6))
        bouton(f, "Reprendre une partie sauvegardée", self.reprendre,
               primaire=False).pack()

    def parcourir(self):
        fichier = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if fichier:
            self.chemin.delete(0, "end")
            self.chemin.insert(0, fichier)

    def creer_champs_pseudos(self):
        try:
            nombre = valider_nombre_joueurs(int(self.spin.get()))
        except ValueError as e:
            messagebox.showerror("Nombre de joueurs", str(e))
            return
        for widget in self.cadre_pseudos.winfo_children():
            widget.destroy()
        self.champs = []
        for i in range(nombre):
            ligne = tk.Frame(self.cadre_pseudos, bg=CARTE)
            ligne.pack(fill="x", pady=2)
            tk.Label(ligne, text=f"Pseudo du joueur {i + 1}", bg=CARTE, fg=GRIS,
                     font=POLICE, width=18, anchor="w").pack(side="left")
            c = champ(ligne)
            c.pack(side="left", padx=6)
            self.champs.append(c)

    def demarrer(self):
        if not self.champs:
            messagebox.showerror("Pseudos", "Saisissez d'abord les pseudos des joueurs.")
            return
        try:
            pseudos = valider_pseudos([c.get() for c in self.champs])
        except ErreurConfiguration as e:
            messagebox.showerror("Pseudos", str(e))
            return
        try:
            projet, fonctionnalites = charger_backlog(self.chemin.get())
        except ErreurBacklog as e:
            messagebox.showerror("Backlog", str(e))
            return
        self.pseudos = pseudos
        self.regle = self.combo.get()
        self.projet = projet
        self.fonctionnalites = fonctionnalites
        self.index, self.tour, self.votes, self.estimations = 0, 1, [], {}
        self.afficher_vote()

    def reprendre(self):
        fichier = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if not fichier:
            return
        try:
            partie = charger_partie(fichier)
        except ErreurSauvegarde as e:
            messagebox.showerror("Sauvegarde", str(e))
            return
        self.projet = partie["projet"]
        self.regle = partie["regle"]
        self.pseudos = partie["pseudos"]
        self.fonctionnalites = partie["fonctionnalites"]
        self.estimations = partie["estimations"]
        self.index, self.tour, self.votes = partie["index"], 1, []
        self.afficher_vote()

    # ---------- écran 2 : vote, joueur par joueur ----------
    def afficher_vote(self):
        f = self.changer_ecran()
        fonc = self.fonctionnalites[self.index]
        total = len(self.fonctionnalites)

        tk.Label(f, text=f"{self.projet}  ·  fonctionnalité {self.index + 1} sur {total}",
                 bg=BG, fg=GRIS, font=POLICE).pack(anchor="w")
        ttk.Progressbar(f, style="Barre.Horizontal.TProgressbar", maximum=total,
                        value=self.index, length=400).pack(fill="x", pady=(4, 10))

        p = panneau(f)
        p.pack(fill="x")
        tk.Label(p, text=f"[{fonc.id}] {fonc.titre}", bg=CARTE, fg=TEXTE,
                 font=POLICE_SOUS_TITRE, wraplength=640, justify="left").pack(anchor="w")
        tk.Label(p, text=f"Tour {self.tour}  ·  règle {self.regle}", bg=CARTE,
                 fg=GRIS, font=POLICE).pack(anchor="w", pady=(2, 0))

        joueur = self.pseudos[len(self.votes)]
        tk.Label(f, text=f"Au tour de {joueur}", bg=BG, fg=PRIMAIRE,
                 font=POLICE_SOUS_TITRE).pack(pady=(14, 2))
        tk.Label(f, text="Les autres joueurs ne regardent pas l'écran : les votes restent cachés.",
                 bg=BG, fg=GRIS, font=POLICE).pack()

        etat = tk.Frame(f, bg=BG)
        etat.pack(pady=6)
        for i, pseudo in enumerate(self.pseudos):
            a_vote = i < len(self.votes)
            tk.Label(etat, text=f"{pseudo} {'✓' if a_vote else '…'}", bg=BG,
                     fg=VERT if a_vote else GRIS, font=POLICE).pack(side="left", padx=8)

        grille = tk.Frame(f, bg=BG)
        grille.pack(pady=8)
        for i, carte in enumerate(CARTES):
            texte = "☕" if carte == "cafe" else str(carte)
            bouton(grille, texte, lambda c=carte: self.voter(c),
                   primaire=carte not in ("?", "cafe"), font=POLICE_CARTE,
                   width=4, height=1).grid(row=i // 4, column=i % 4, padx=6, pady=6)

    def voter(self, carte):
        self.votes.append(carte)
        if len(self.votes) == len(self.pseudos):
            self.afficher_revelation()
        else:
            self.afficher_vote()

    # ---------- écran 3 : révélation et validation ----------
    def afficher_revelation(self):
        f = self.changer_ecran()
        resultat = verifier_tour(self.votes, self.tour, self.regle)

        tk.Label(f, text="Révélation des votes", bg=BG, fg=TEXTE,
                 font=POLICE_SOUS_TITRE).pack(anchor="w", pady=(0, 10))

        rangee = tk.Frame(f, bg=BG)
        rangee.pack(pady=6)
        for pseudo, vote in zip(self.pseudos, self.votes):
            tuile = tk.Frame(rangee, bg=CARTE, highlightthickness=1,
                             highlightbackground=BORD, padx=16, pady=10)
            tuile.pack(side="left", padx=6)
            tk.Label(tuile, text="☕" if vote == "cafe" else str(vote), bg=CARTE,
                     fg=PRIMAIRE, font=("Segoe UI", 24, "bold")).pack()
            tk.Label(tuile, text=pseudo, bg=CARTE, fg=GRIS, font=POLICE).pack()

        messages = {
            "valide": (f"Fonctionnalité validée : {resultat['valeur']}", VERT),
            "pause": ("Tous les joueurs ont joué Café : pause.", ORANGE),
            "discussion": ("Un « ? » a été joué : discutez, puis revotez.", ORANGE),
            "reprendre": ("Café isolé : le vote est repris.", ORANGE),
            "revote": ("Pas d'accord : discutez, puis revotez.", ROUGE),
        }
        texte, couleur = messages[resultat["action"]]
        tk.Label(f, text=texte, bg=BG, fg=couleur, font=POLICE_SOUS_TITRE,
                 wraplength=640).pack(pady=18)
        bouton(f, "Continuer", lambda: self.suivant(resultat)).pack()

    def suivant(self, resultat):
        action = resultat["action"]
        if action == "valide":
            self.estimations[self.fonctionnalites[self.index].id] = resultat["valeur"]
            self.index += 1
            self.tour, self.votes = 1, []
            if self.index == len(self.fonctionnalites):
                self.afficher_final()
            else:
                self.afficher_vote()
        elif action == "pause":
            self.afficher_pause()
        else:
            if action != "reprendre":
                self.tour += 1
            self.votes = []
            self.afficher_vote()

    # ---------- écrans de fin ----------
    def afficher_final(self):
        f = self.changer_ecran()
        tk.Label(f, text="Backlog estimé", bg=BG, fg=TEXTE,
                 font=POLICE_SOUS_TITRE).pack(anchor="w", pady=(0, 10))
        p = panneau(f)
        p.pack(fill="x")
        for i, fonc in enumerate(self.fonctionnalites):
            tk.Label(p, text=f"[{fonc.id}] {fonc.titre}", bg=CARTE, fg=TEXTE,
                     font=POLICE, anchor="w").grid(row=i, column=0, sticky="w", pady=4)
            tk.Label(p, text=str(self.estimations[fonc.id]), bg=CARTE, fg=PRIMAIRE,
                     font=POLICE_GRAS).grid(row=i, column=1, sticky="e", padx=(30, 0))
        p.columnconfigure(0, weight=1)
        bouton(f, "Exporter les résultats (JSON)", self.exporter).pack(pady=(18, 6))
        bouton(f, "Nouvelle partie", self.nouvelle_partie, primaire=False).pack()

    def exporter(self):
        chemin = filedialog.asksaveasfilename(defaultextension=".json",
                                              filetypes=[("JSON", "*.json")],
                                              initialfile="export.json")
        if not chemin:
            return
        exporter_estimations(chemin, self.projet, self.regle,
                             self.fonctionnalites, self.estimations)
        messagebox.showinfo("Export", f"Résultats enregistrés dans :\n{chemin}")

    def afficher_pause(self):
        f = self.changer_ecran()
        tk.Label(f, text="Pause café ☕", bg=BG, fg=TEXTE,
                 font=POLICE_SOUS_TITRE).pack(pady=(20, 8))
        tk.Label(f, text="Tous les joueurs ont joué Café : sauvegardez la partie "
                         "pour la reprendre plus tard.",
                 bg=BG, fg=GRIS, font=POLICE, wraplength=560).pack()
        bouton(f, "Sauvegarder la partie", self.sauvegarder).pack(pady=(18, 6))
        bouton(f, "Retour au menu", self.nouvelle_partie, primaire=False).pack()

    def sauvegarder(self):
        chemin = filedialog.asksaveasfilename(defaultextension=".json",
                                              filetypes=[("JSON", "*.json")],
                                              initialfile="sauvegarde.json")
        if not chemin:
            return
        sauvegarder_partie(chemin, self.projet, self.regle, self.pseudos,
                           self.fonctionnalites, self.estimations, self.index)
        messagebox.showinfo("Sauvegarde", f"Partie sauvegardée dans :\n{chemin}")

    def nouvelle_partie(self):
        self.reinitialiser()
        self.afficher_config()


if __name__ == "__main__":
    Application().mainloop()