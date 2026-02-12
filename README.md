# 🧩 XML Formater Tool

Outil Python avec interface graphique (Tkinter) permettant de :

- ✅ Convertir un fichier XML en HTML
- ✅ Combiner plusieurs fichiers XML en un seul
- ✅ Convertir plusieurs fichiers XML en HTML en une seule fois

---

## 📦 Dépendances

Le script installe automatiquement les dépendances manquantes :

- `tkinter`
- `tqdm`
- `colorama`

Si besoin, vous pouvez les installer manuellement :

```bash
pip install tqdm colorama
```

> ⚠️ Tkinter est généralement inclus avec Python.

---

## 🚀 Lancement du script

Exécutez simplement :

```bash
python nXLMFormater.py
```

Un menu en console s'affiche :

```
1 : Formater un xml
2 : Combiner des xml en un seul fichier
3 : Formater plusieurs XML
```

---

# 📌 Fonctionnalités

---

## 1️⃣ Formater un XML en HTML

- Sélectionner un fichier `.xml`
- Choisir un dossier de sauvegarde (optionnel)
- Cliquer sur **Convertir**

🔹 Le fichier est converti en `.html`  
🔹 Le contenu XML est encapsulé dans :

```html
<pre>
...
</pre>
```

🔹 Les retours à la ligne sont remplacés par `<br>` pour affichage navigateur

---

## 2️⃣ Combiner plusieurs XML

- Sélectionner plusieurs fichiers `.xml`
- Choisir un dossier de sauvegarde
- Entrer un nom de fichier
- Cliquer sur **Sauvegarder**

🔹 Tous les fichiers sont fusionnés dans un seul `.xml`

---

## 3️⃣ Formater plusieurs XML en HTML

- Sélectionner plusieurs fichiers `.xml`
- Choisir un dossier de sauvegarde (sinon dossier courant)
- Conversion automatique en `.html`

Chaque fichier :

```
fichier.xml → fichier.html
```

---

# 🖥 Interface

- Interface graphique réalisée avec **Tkinter**
- Logs affichés en console
- Messages colorés grâce à **Colorama**
- Barre de progression simulée avec **tqdm**

---

# 📁 Structure du projet

Aucun dossier spécifique requis.

Le script fonctionne en standalone.

---

# ⚠️ Remarques

- Si aucun dossier de sauvegarde n'est sélectionné :
  - La conversion multiple sauvegarde dans le dossier courant
- Les fichiers XML sont traités comme du texte (pas de parsing XML avancé)
- La barre de progression dans la conversion simple est simulée
