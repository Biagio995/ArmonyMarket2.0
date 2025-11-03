# ArmonyMarket

ArmonyMarket è una piattaforma web per la pubblicazione e la gestione di annunci online. Questa guida è pensata per sviluppatori esterni e spiega come configurare l'ambiente, avviare i servizi locali (Laravel + frontend + chatbot Python) e testare le funzionalità principali.

---

## Contenuto rapido

- Backend: Laravel (PHP)
- Frontend: Vite + JavaScript + Blade
- Python service: FastAPI + LangChain (chatbot)
- Database: MySQL / MariaDB

---

## Requisiti

- PHP >= 8.1
- Composer
- Node.js + npm
- Python 3.10+ (virtualenv o Poetry consigliato)
- MySQL / MariaDB

---

## Setup locale (passaggi essenziali)

1) Clona il repository

```bash
git clone <repo-url>
cd <repo-folder>
```

2) Configura Laravel

```bash
composer install
cp .env.example .env
php artisan key:generate
# Modifica .env per DB, mail, ecc.
php artisan migrate --seed
```

3) Frontend

```bash
npm install
# Avvio sviluppo
npm run dev
# Per build produzione
npm run build
```

4) Python chatbot service

Il servizio si trova in `src/info_ArmonyMarket` e utilizza LangChain v1 + OpenAI.

Consigliato (Poetry):

```bash
cd src/info_ArmonyMarket
poetry install
poetry run uvicorn info_ArmonyMarket.api:app --reload --host 127.0.0.1 --port 8000
```

Alternativa (venv + pip):

```bash
cd src/info_ArmonyMarket
python -m venv .venv
source .venv/Scripts/activate    # su Windows con bash.exe
pip install -r requirements.txt  # se disponibile
uvicorn info_ArmonyMarket.api:app --reload --host 127.0.0.1 --port 8000
```

> Nota: il servizio proverà a caricare automaticamente le variabili da `.env` se `python-dotenv` è installato.

---

## Variabili d'ambiente principali

Usare il file `.env` alla radice del progetto (copia `.env.example`).

- `OPENAI_API_KEY` — chiave OpenAI (necessaria per il servizio Python)
- `CHATBOT_API_URL` — URL dove è raggiungibile il servizio Python (es. `http://127.0.0.1:8000/chatbot/message`)
- Laravel: DB credentials, APP_URL, ecc.

Non committare `.env` nel repository.

---

## Endpoint utili

- Laravel (proxy frontend -> Python):
  - POST `/chatbot/message` — la route che il JS del frontend usa per inviare prompt; il controller cerca nel catalogo e inoltra al servizio Python solo se trova risultati.

- Python FastAPI:
  - POST `/chatbot/message` — riceve payload { prompt, session_id?, context?, system_instruction? } e ritorna { response, session_id }.

---

## Come testare il chatbot (smoke test)

1. Copia `.env.example` in `.env` e inserisci `OPENAI_API_KEY`.

```bash
cp .env.example .env
# edit .env e incolla OPENAI_API_KEY=sk-...
```

2. Avvia il servizio Python e Laravel (php artisan serve o webserver)

3. Prova con curl direttamente al servizio Python:

```bash
curl -s -X POST http://127.0.0.1:8000/chatbot/message \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Cerco una giacca blu taglia M"}' | jq
```

4. Oppure prova dal frontend: apri l'app e usa il bottone chat (in basso a sinistra).

---

## Architettura e comportamento del chatbot

- Il chatbot è un microservice Python che riceve prompt e (se disponibili) un contesto di prodotti trovato nel DB. Il controller Laravel cerca articoli pertinenti e:
  - se non ci sono corrispondenze, risponde direttamente con un messaggio di scuse (non chiama OpenAI)
  - se trova risultati, invia un contesto limitato + istruzioni di sistema al modello affinché risponda usando solo gli articoli forniti

- Sessioni conversazionali sono memorizzate in memoria (PoC). Per ambiente di produzione usare Redis/DB.

---

## Contribuire

- Crea una branch `feature/*` o `fix/*` a partire da `main`.
- Apri una PR con descrizione e test dove possibile.
- Non includere chiavi sensibili nei commit.

---

## Test

Esegui i test Laravel:

```bash
php artisan test
```

---

## Licenza

MIT


9. **Watermark personalizzato**  
   - Protezione delle immagini degli utenti  

10. **Ricerca full-text**  
    - Motore di ricerca interno con analisi su titoli e descrizioni  

---

## 🛠️ Tecnologie utilizzate  

- **Backend**: [Laravel](https://laravel.com/)  
- **Frontend**: [Vite](https://vitejs.dev/), JavaScript, Blade  
- **Database**: MySQL / MariaDB  
- **Testing**: PHPUnit  
- **AI & Image Processing**: librerie di riconoscimento immagini  

---

## ⚙️ Installazione  

### Requisiti  
- PHP >= 8.1  
- Composer  
- Node.js + npm  
- MySQL o MariaDB  

### Setup  

```bash
# Clonare il repository
git clone <repo-url>

# Entrare nella cartella del progetto
cd presto_la-rosa_carannante_neve

# Installare dipendenze PHP
composer install

# Installare dipendenze JS
npm install

# Copiare il file di configurazione
cp .env.example .env

# Generare la key di Laravel
php artisan key:generate

# Configurare database nel file .env e poi
php artisan migrate --seed
```

### Avvio in locale  

```bash
# Avvio server Laravel
php artisan serve

# Avvio build frontend
npm run dev
```

---

## ✅ Testing  

Eseguire i test con:  

```bash
php artisan test
```

---

## 👥 Ruoli  

- **Utente registrato**: pubblica e gestisce annunci  
- **Revisore**: approva o rifiuta gli annunci caricati  
- **Amministratore**: gestione completa del sistema  

---

## 📄 Licenza  
Questo progetto è rilasciato sotto licenza MIT.  
