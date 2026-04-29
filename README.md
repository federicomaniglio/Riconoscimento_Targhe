# 🚗 Riconoscimento Targhe (Guida Super Semplice)

Questo programma usa la webcam per leggere le targhe delle auto. È facile da usare e configurare!

---

## 🛠 1. Cosa ti serve prima di iniziare
Assicurati di avere queste cose installate sul tuo computer:
*   **Python**: Se non ce l'hai, scaricalo da [python.org](https://www.python.org/).
*   **Webcam**: Deve essere collegata e funzionante.

---

## 🚀 2. Come installare tutto (Passo dopo passo)

### **0. Scarica il progetto**
Prima di tutto, devi avere i file sul tuo computer. Apri il terminale e scrivi:
```bash
git clone https://github.com/federicomaniglio/Riconoscimento_Targhe.git
cd Riconoscimento_Targhe
```
*(Se lo hai scaricato come file ZIP, estrailo e apri il terminale dentro la cartella).*

### **A. Crea l'ambiente virtuale** (Serve per non fare pasticci con altri programmi)

#### **Opzione 1: Usando PyCharm (Il modo più facile)**
1. Apri il progetto in **PyCharm**.
2. In basso a destra, clicca su **"No Interpreter"** (o sulla versione di Python scritta lì).
3. Clicca su **"Add New Interpreter"** e poi su **"Add Local Interpreter..."**.
4. Scegli **"Virtualenv Environment"** a sinistra.
5. Assicurati che sia selezionato **"New"** e clicca su **"OK"**.
6. PyCharm creerà tutto da solo!

#### **Opzione 2: Usando il terminale**
**Su Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Su Linux o Mac:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### **B. Installa le librerie necessarie**
Ora scrivi questo e premi Invio:
```bash
pip install -r requirements.txt
```
*Questo comando installerà automaticamente OpenCV e SimpleLPR.*

---

## 🎮 3. Come usare il programma

1.  **Avvia il programma**:
    ```bash
    python main.py
    ```
2.  **Guarda la webcam**: Si aprirà una finestra con il video.
3.  **Scatta la foto**: Quando vedi una targa, premi il tasto **'S'** sulla tastiera.
4.  **Leggi il risultato**: Il programma salverà la foto e scriverà il numero della targa nel terminale!
5.  **Per uscire**: Premi il tasto **'Q'** o chiudi la finestra.

---

## 📝 Note importanti
- Il programma è impostato per leggere le **targhe italiane**.
- Se premi 'S' e non succede nulla, assicurati di aver cliccato sulla finestra del video prima di premere il tasto.
- La foto scattata verrà salvata con il nome `car_image.jpg`.
