#!/usr/bin/env python3
"""Genera i dati simulati del corso IDeS 2026-27.

Produce i file JSON descritti nella sezione "Formato comune dei dati" del
catalogo (CATALOGO.md), per le due famiglie di moduli:

    civic-points/   comune, cittadini, organizzatori, attivita, presenze,
                    movimenti, regole, votazione
    studenti/       organi, rappresentanti, sedute, punti, posizioni,
                    consultazioni, questionari, azioni, elezioni

Il generatore usa solo la libreria standard di Python e un seme fisso:
rieseguito, produce sempre gli stessi file. Per una variante:

    python3 genera_dati.py --seme 7

I file elezioni.json contiene numeri veri (elezioni studentesche Uniud 2025);
tutto il resto e' simulato.
"""

import argparse
import hashlib
import json
import random
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

TZ = timezone(timedelta(hours=1))
QUI = Path(__file__).resolve().parent


def scrivi(cartella, nome, dati):
    cartella.mkdir(parents=True, exist_ok=True)
    with open(cartella / nome, "w", encoding="utf-8") as f:
        json.dump(dati, f, ensure_ascii=False, indent=2)
        f.write("\n")


def iso(dt):
    return dt.isoformat(timespec="minutes")


# ---------------------------------------------------------------------------
# Civic Points
# ---------------------------------------------------------------------------

QUARTIERI = ["Centro", "Borgo Nord", "San Rocco", "Villaggio", "Stazione", "Colline"]
FASCE = [("14-17", 40), ("18-24", 110), ("25-34", 130), ("35-49", 190),
         ("50-64", 180), ("65+", 150)]
CATEGORIE = [("ambiente", 55), ("cultura", 70), ("salute", 40), ("sociale", 55),
             ("sport", 40), ("partecipazione", 28), ("religione", 6), ("politica", 6)]
TITOLI = {
    "ambiente": ["Pulizia del parco", "Piantumazione alberi", "Raccolta rifiuti lungo il fiume"],
    "cultura": ["Conferenza in biblioteca", "Visita guidata al museo", "Lettura ad alta voce"],
    "salute": ["Camminata di gruppo", "Incontro sulla prevenzione", "Ginnastica al parco"],
    "sociale": ["Doposcuola volontario", "Pranzo con gli anziani", "Raccolta alimentare"],
    "sport": ["Torneo di quartiere", "Corsa non competitiva", "Giornata dello sport"],
    "partecipazione": ["Assemblea di quartiere", "Incontro sul bilancio", "Laboratorio sulle opere pubbliche"],
    "religione": ["Incontro della comunita' parrocchiale", "Festa della comunita' islamica"],
    "politica": ["Incontro pubblico di un partito", "Raccolta firme di un comitato"],
}
OPERE = [
    ("Nuova illuminazione del parco", 38000), ("Pista ciclabile Borgo Nord - Centro", 120000),
    ("Rifacimento campo da basket", 45000), ("Arredo e giochi area bimbi Colline", 30000),
    ("Biblioteca: sala studio serale", 25000), ("Orti urbani San Rocco", 18000),
    ("Marciapiede via della Stazione", 64000), ("Panchine e fontanelle", 12000),
    ("Skate park", 70000), ("Riqualificazione piazzetta Villaggio", 55000),
    ("Rastrelliere e bike sharing", 22000), ("Spazio giovani nel centro civico", 40000),
]


def civic_points(rnd, out):
    anno = 2027
    comune = {
        "id": "com-001",
        "nome": "Comune di Esempio (simulato)",
        "codice_istat": "000000",
        "popolazione": 10000,
        "quartieri": [{"id": f"qua-{i+1}", "nome": n} for i, n in enumerate(QUARTIERI)],
    }
    q_ids = [q["id"] for q in comune["quartieri"]]

    # Cittadini: 800, di cui 40 minorenni (14-17) e 30 non residenti.
    fasce = [f for f, n in FASCE for _ in range(n)]
    rnd.shuffle(fasce)
    non_residenti = set(rnd.sample(range(800), 30))
    cittadini = []
    for i in range(800):
        cittadini.append({
            "id": f"cit-{i+1:04d}",
            "quartiere_id": rnd.choice(q_ids),
            "fascia_eta": fasce[i],
            "residente": i not in non_residenti,
            "iscritto_il": (date(2026, 9, 1) + timedelta(days=rnd.randrange(150))).isoformat(),
        })

    # Organizzatori: 3 uffici del comune, 18 associazioni con patrocinio, 4 senza.
    organizzatori = []
    for i in range(3):
        organizzatori.append({"id": f"org-{i+1:02d}", "tipo": "ente",
                              "nome": ["Ufficio cultura", "Ufficio ambiente", "Ufficio partecipazione"][i],
                              "atto": None, "pacchetto_punti": 40000})
    for i in range(18):
        organizzatori.append({"id": f"org-{i+4:02d}", "tipo": "associazione",
                              "nome": f"Associazione {i+1} (simulata)",
                              "atto": {"numero": f"{i+11}/2027",
                                       "data": (date(2027, 1, 2) + timedelta(days=i // 3)).isoformat()},
                              "pacchetto_punti": rnd.choice([1500, 2000, 3000, 4000])})
    for i in range(4):
        organizzatori.append({"id": f"org-{i+22:02d}", "tipo": "associazione",
                              "nome": f"Associazione senza patrocinio {i+1} (simulata)",
                              "atto": None, "pacchetto_punti": 0})
    con_punti = [o for o in organizzatori if o["pacchetto_punti"] > 0]

    # Attivita': 300 nell'anno.
    cats = [c for c, n in CATEGORIE for _ in range(n)]
    rnd.shuffle(cats)
    attivita = []
    for i, cat in enumerate(cats):
        inizio = datetime(anno, 1, 15, tzinfo=TZ) + timedelta(days=rnd.randrange(330),
                                                              hours=rnd.choice([9, 10, 15, 17, 18, 20]))
        org = rnd.choice(con_punti if cat not in ("religione", "politica") else con_punti[3:])
        attivita.append({
            "id": f"att-{i+1:04d}",
            "organizzatore_id": org["id"],
            "titolo": rnd.choice(TITOLI[cat]),
            "categoria": cat,
            "inizio": iso(inizio),
            "durata_minuti": rnd.choice([60, 90, 120, 180]),
            "quartiere_id": rnd.choice(q_ids),
            "punti": rnd.choice([5, 10, 10, 15, 20]),
            "da_remoto": rnd.random() < 0.1,
        })
    attivita.sort(key=lambda a: a["inizio"])
    for i, a in enumerate(attivita):
        a["id"] = f"att-{i+1:04d}"
    rare = [a for a in attivita if a["categoria"] in ("religione", "politica")]
    comuni_att = [a for a in attivita if a["categoria"] not in ("religione", "politica")]

    # Presenze: 60% dei cittadini 1-2 volte, 30% 3-20 volte, 10% 21-40 volte.
    ordine = list(range(800))
    rnd.shuffle(ordine)
    quante = {}
    for k, idx in enumerate(ordine):
        if k < 480:
            quante[idx] = rnd.randint(1, 2)
        elif k < 720:
            quante[idx] = rnd.randint(3, 20)
        else:
            quante[idx] = rnd.randint(21, 40)
    presenze = []
    pres_rare = {a["id"]: 0 for a in rare}
    for idx, n in quante.items():
        scelte = rnd.sample(comuni_att, n)
        if rnd.random() < 0.03:  # pochissimi partecipano ad attivita' religiose o politiche
            a = rnd.choice(rare)
            if pres_rare[a["id"]] < 12:
                scelte.append(a)
                pres_rare[a["id"]] += 1
        for a in scelte:
            inizio = datetime.fromisoformat(a["inizio"])
            presenze.append({
                "cittadino_id": cittadini[idx]["id"],
                "attivita_id": a["id"],
                "registrata_il": iso(inizio + timedelta(minutes=rnd.randint(-10, 30))),
                "metodo": "qr" if rnd.random() < 0.95 else "manuale",
            })

    att_by_id = {a["id"]: a for a in attivita}
    anomalie = []

    # Anomalia 1: presenza registrata due volte.
    p = rnd.choice(presenze)
    presenze.append(dict(p))
    anomalie.append(f"presenza doppia: {p['cittadino_id']} a {p['attivita_id']}")
    # Anomalia 2: presenza registrata dopo la fine dell'attivita'.
    a = rnd.choice(comuni_att)
    fine = datetime.fromisoformat(a["inizio"]) + timedelta(minutes=a["durata_minuti"])
    c = rnd.choice(cittadini)
    presenze.append({"cittadino_id": c["id"], "attivita_id": a["id"],
                     "registrata_il": iso(fine + timedelta(hours=3)), "metodo": "qr"})
    anomalie.append(f"presenza dopo la fine: {c['id']} a {a['id']}")

    presenze.sort(key=lambda p: p["registrata_il"])
    for i, p in enumerate(presenze):
        p["id"] = f"pre-{i+1:05d}"
    presenze = [{"id": p["id"], **{k: v for k, v in p.items() if k != "id"}} for p in presenze]

    # Anomalia 3: un'associazione supera il suo pacchetto di punti.
    usati = {}
    for p in presenze:
        o = att_by_id[p["attivita_id"]]["organizzatore_id"]
        usati[o] = usati.get(o, 0) + att_by_id[p["attivita_id"]]["punti"]
    assoc = [o for o in organizzatori if o["tipo"] == "associazione" and o["pacchetto_punti"] > 0]
    target = max(assoc, key=lambda o: usati.get(o["id"], 0))
    target["pacchetto_punti"] = max(500, (usati.get(target["id"], 0) * 8) // 10 // 100 * 100)
    anomalie.append(f"pacchetto superato: {target['id']} (pacchetto {target['pacchetto_punti']}, "
                    f"assegnati {usati.get(target['id'], 0)})")

    # Regole (fornite dal docente finche' il modulo 5 non le produce).
    regole = {
        "versione": "0.1-docente",
        "valide_dal": f"{anno}-01-01",
        "tetto_punti_annui": 500,
        "punti_max_attivita": 20,
        "somma_bilancio_euro": 150000,
        "eta_minima_voto": 16,
        "regola_conteggio": "quote_uguali",
        "fonti": {k: "da definire nel regolamento (modulo 5)" for k in
                  ["tetto_punti_annui", "punti_max_attivita", "somma_bilancio_euro",
                   "eta_minima_voto", "regola_conteggio"]},
    }

    # Movimenti: registro a sola aggiunta, ogni riga con l'impronta della precedente.
    movimenti = []
    prec = "0" * 64

    def aggiungi(quando, da, a, punti, causale, rif):
        nonlocal prec
        riga = {"n": len(movimenti) + 1, "quando": quando, "da": da, "a": a, "punti": punti,
                "causale": causale, "riferimento": rif, "hash_precedente": prec}
        prec = hashlib.sha256(json.dumps(riga, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        movimenti.append(riga)

    for o in organizzatori:
        if o["pacchetto_punti"] > 0:
            quando = (o["atto"]["data"] if o["atto"] else f"{anno}-01-02") + "T09:00+01:00"
            aggiungi(quando, "com-001", o["id"], o["pacchetto_punti"], "pacchetto",
                     o["atto"]["numero"] if o["atto"] else "dotazione ufficio")
    righe = movimenti + [
        {"quando": p["registrata_il"], "da": att_by_id[p["attivita_id"]]["organizzatore_id"],
         "a": p["cittadino_id"], "punti": att_by_id[p["attivita_id"]]["punti"],
         "causale": "presenza", "riferimento": p["id"]} for p in presenze]
    righe.sort(key=lambda m: (datetime.fromisoformat(m["quando"]), m["causale"] != "pacchetto"))
    prec = "0" * 64
    movimenti = []
    for r in righe:
        aggiungi(r["quando"], r["da"], r["a"], r["punti"], r["causale"], r["riferimento"])

    # Anomalia 4: un cittadino oltre il tetto annuo.
    tot = {}
    for m in movimenti:
        if m["causale"] == "presenza":
            tot[m["a"]] = tot.get(m["a"], 0) + m["punti"]
    oltre = [c for c, t in tot.items() if t > regole["tetto_punti_annui"]]
    if oltre:
        anomalie.append(f"oltre il tetto annuo: {', '.join(sorted(oltre)[:5])}"
                        + (" ..." if len(oltre) > 5 else ""))
    else:
        c = max(tot, key=tot.get)
        aggiungi(f"{anno}-12-01T10:00+01:00", "com-001", c,
                 regole["tetto_punti_annui"] - tot[c] + 40, "correzione", "simulata")
        anomalie.append(f"oltre il tetto annuo: {c} (correzione manuale)")

    # Votazione: schede dei cittadini residenti, non 14-17, con almeno un punto.
    opere = [{"id": f"ope-{i+1:02d}", "titolo": t, "costo_euro": c,
              "quartiere_id": rnd.choice(q_ids), "cup": None} for i, (t, c) in enumerate(OPERE)]
    schede = []
    for c in cittadini:
        if not c["residente"] or c["fascia_eta"] == "14-17" or c["id"] not in tot:
            continue
        if rnd.random() < 0.55:
            k = rnd.randint(1, 4)
            pesi = [3 if o["quartiere_id"] == c["quartiere_id"] else 1 for o in opere]
            scelte = set()
            while len(scelte) < k:
                scelte.add(rnd.choices(opere, weights=pesi)[0]["id"])
            schede.append({"cittadino_id": c["id"], "opere_scelte": sorted(scelte),
                           "peso": min(tot[c["id"]], regole["tetto_punti_annui"])})
    votazione = {"anno": anno, "somma_euro": regole["somma_bilancio_euro"],
                 "opere": opere, "schede": schede}

    d = out / "civic-points"
    for nome, dati in [("comune.json", comune), ("cittadini.json", cittadini),
                       ("organizzatori.json", organizzatori), ("attivita.json", attivita),
                       ("presenze.json", presenze), ("movimenti.json", movimenti),
                       ("regole.json", regole), ("votazione.json", votazione)]:
        scrivi(d, nome, dati)
    return anomalie, {"cittadini": len(cittadini), "attivita": len(attivita),
                      "presenze": len(presenze), "movimenti": len(movimenti),
                      "schede": len(schede)}


# ---------------------------------------------------------------------------
# Partecipazione studentesca
# ---------------------------------------------------------------------------

TEMI = {
    "didattica": ["Offerta formativa {a}: attivazione dei corsi", "Modifica del regolamento didattico",
                  "Calendario delle lezioni e degli esami", "Programmazione degli accessi"],
    "studenti": ["Tasse e contributi studenteschi", "Borse di collaborazione part-time",
                 "Regolamento delle aule studio", "Servizi agli studenti con disabilita'"],
    "ricerca": ["Accordo di collaborazione scientifica", "Assegni di ricerca: ripartizione",
                "Progetti di ricerca di ateneo"],
    "bilancio": ["Bilancio di previsione", "Variazioni di bilancio", "Bilancio di esercizio"],
    "personale": ["Programmazione del personale", "Chiamata di un professore",
                  "Afferenze ai dipartimenti"],
    "convenzioni": ["Convenzione con un ente del territorio", "Protocollo d'intesa con la Regione",
                    "Rinnovo di un accordo quadro"],
}
ESITI = [("approvata", 82), ("non approvata", 3), ("rinviata", 5), ("comunicazione", 10)]


def studenti(rnd, out):
    organi = [
        {"id": "org-sa", "nome": "Senato accademico", "livello": "ateneo", "posti_studenti": 3,
         "mandato_anni": 2, "giorni_convocazione": 7, "giorni_invio_documenti": 5,
         "fonti": "valori simulati: il modulo 1 li ricava da Statuto e regolamenti"},
        {"id": "org-cda", "nome": "Consiglio di amministrazione", "livello": "ateneo",
         "posti_studenti": 2, "mandato_anni": 2, "giorni_convocazione": 7,
         "giorni_invio_documenti": 5,
         "fonti": "valori simulati: il modulo 1 li ricava da Statuto e regolamenti"},
        {"id": "org-dip", "nome": "Consiglio di dipartimento (simulato)", "livello": "dipartimento",
         "posti_studenti": 4, "mandato_anni": 2, "giorni_convocazione": 5,
         "giorni_invio_documenti": 3,
         "fonti": "valori simulati: il modulo 1 li ricava da Statuto e regolamenti"},
    ]
    liste = ["NEXT UniUd", "UDU Udine - Unione degli Universitari"]
    rappresentanti = []
    n = 1
    for o in organi:
        for k in range(o["posti_studenti"]):
            rappresentanti.append({"id": f"rap-{n:02d}", "organo_id": o["id"],
                                   "lista": liste[0] if k < (o["posti_studenti"] + 1) // 2 else liste[1],
                                   "dal": "2025-10-01", "al": "2027-09-30"})
            n += 1

    sedute, punti, posizioni, consultazioni = [], [], [], []
    quante = {"org-sa": 16, "org-cda": 14, "org-dip": 10}
    ns = 1
    npu = 1
    for o in organi:
        giorni = sorted(rnd.sample(range(30, 700), quante[o["id"]]))
        reps = [r for r in rappresentanti if r["organo_id"] == o["id"]]
        for g in giorni:
            data = date(2025, 10, 1) + timedelta(days=g)
            if data.weekday() >= 5:
                data += timedelta(days=7 - data.weekday())
            convocata = data - timedelta(days=o["giorni_convocazione"] + rnd.randint(0, 3))
            in_ritardo = rnd.random() < 0.33
            ant = (rnd.randint(0, o["giorni_invio_documenti"] - 1) if in_ritardo
                   else o["giorni_invio_documenti"] + rnd.randint(0, 3))
            sid = f"sed-{ns:03d}"
            sedute.append({"id": sid, "organo_id": o["id"], "data": data.isoformat(),
                           "convocata_il": convocata.isoformat(),
                           "documenti_inviati_il": (data - timedelta(days=ant)).isoformat()})
            ns += 1
            for num in range(1, rnd.randint(8, 12) + 1):
                tema = rnd.choice(list(TEMI))
                titolo = rnd.choice(TEMI[tema]).format(a=f"{data.year}/{data.year+1}")
                esito = rnd.choices([e for e, _ in ESITI], weights=[w for _, w in ESITI])[0]
                pid = f"pun-{npu:04d}"
                punti.append({"id": pid, "seduta_id": sid, "numero": num, "titolo": titolo,
                              "tema": tema, "esito": esito})
                npu += 1
                if esito != "comunicazione":
                    for r in reps:
                        assente = rnd.random() < 0.1
                        voto = "assente" if assente else rnd.choices(
                            ["favorevole", "contrario", "astenuto"], weights=[80, 8, 12])[0]
                        posizioni.append({"punto_id": pid, "rappresentante_id": r["id"],
                                          "intervento": (not assente) and rnd.random() < 0.2,
                                          "voto": voto})
                if tema in ("didattica", "studenti") and rnd.random() < 0.25:
                    chiusa = data - timedelta(days=1)
                    aperta = chiusa - timedelta(days=rnd.randint(1, 5))
                    tot = rnd.randint(15, 300)
                    a = rnd.randint(0, tot)
                    b = rnd.randint(0, tot - a)
                    consultazioni.append({
                        "id": f"con-{len(consultazioni)+1:03d}", "punto_id": pid,
                        "aperta_il": aperta.isoformat(), "chiusa_il": chiusa.isoformat(),
                        "domanda": f"Come dovrebbero votare i rappresentanti su: {titolo}?",
                        "risultati": {"favorevole": a, "contrario": b, "astensione": tot - a - b}})

    domande = ["Conoscenze preliminari sufficienti", "Carico di studio proporzionato",
               "Materiale didattico adeguato", "Modalita' d'esame chiare", "Orari rispettati",
               "Il docente stimola l'interesse", "Il docente espone in modo chiaro",
               "Attivita' integrative utili", "Coerenza con il programma",
               "Docente reperibile", "Interesse per gli argomenti", "Soddisfazione complessiva"]
    questionari = []
    for corso in ["cds-informatica-l", "cds-informatica-lm", "cds-iot-l"]:
        base = rnd.uniform(2.9, 3.3)
        for anno in [2023, 2024, 2025]:
            for i, d in enumerate(domande):
                questionari.append({"corso_id": corso, "anno": anno, "domanda": f"D{i+1:02d} {d}",
                                    "media": round(min(4, max(1, base + rnd.uniform(-0.4, 0.4))), 2),
                                    "risposte": rnd.randint(120, 900)})
    azioni = [
        {"id": "azi-001", "corso_id": "cds-informatica-l", "anno": 2024,
         "problema": "Carico di studio percepito come eccessivo al primo anno",
         "azione": "Revisione della distribuzione dei crediti tra primo e secondo semestre",
         "documento": "simulato", "pagina": None},
        {"id": "azi-002", "corso_id": "cds-informatica-lm", "anno": 2024,
         "problema": "Modalita' d'esame poco chiare in alcuni insegnamenti",
         "azione": "Pubblicazione delle modalita' d'esame nel syllabus prima dell'inizio delle lezioni",
         "documento": "simulato", "pagina": None},
    ]

    # Segnalazioni degli studenti di un corso (modulo 3), tutte simulate.
    categorie = {
        "aule": ["Aula troppo piccola per il numero di iscritti", "Prese elettriche insufficienti in aula",
                 "Riscaldamento non funzionante in laboratorio"],
        "orari": ["Due insegnamenti obbligatori sovrapposti", "Lezioni fino alle 19 il venerdi'",
                  "Appelli troppo vicini nella sessione estiva"],
        "carico": ["Progetto finale troppo lungo rispetto ai crediti",
                   "Troppi esercizi settimanali obbligatori"],
        "materiale": ["Slide pubblicate dopo la lezione", "Registrazioni delle lezioni mancanti",
                      "Esercizi senza soluzioni"],
    }
    segnalazioni = []
    for k in range(60):
        cat = rnd.choice(list(categorie))
        aperta = date(2026, 3, 1) + timedelta(days=rnd.randint(0, 200))
        sostegni = int(rnd.paretovariate(1.3) * 3)
        stato = rnd.choices(["aperta", "portata in consiglio", "risolta", "respinta"],
                            weights=[35, 20, 30, 15])[0]
        s = {"id": f"seg-{k+1:03d}", "corso_id": "cds-informatica-l", "categoria": cat,
             "testo": rnd.choice(categorie[cat]), "aperta_il": aperta.isoformat(),
             "sostegni": sostegni, "stato": stato, "portata_in_consiglio_il": None,
             "chiusa_il": None, "risposta": None}
        if stato != "aperta":
            s["portata_in_consiglio_il"] = (aperta + timedelta(days=rnd.randint(7, 60))).isoformat()
        if stato in ("risolta", "respinta"):
            s["chiusa_il"] = (date.fromisoformat(s["portata_in_consiglio_il"])
                              + timedelta(days=rnd.randint(0, 90))).isoformat()
            s["risposta"] = ("Il consiglio di corso ha deciso un intervento" if stato == "risolta"
                             else "Respinta: motivazione da scrivere a cura del consiglio di corso")
        segnalazioni.append(s)

    # Dati veri: elezioni studentesche Uniud 2025, PDF dei risultati dell'ateneo.
    fonte = ("https://www.uniud.it/it/ateneo-uniud/elezioni-uniud/uniud-elezioni-studentesche/"
             "documenti-elezioni-studentesche-2025/risultati-elezioni.pdf")
    proclamazione = ("https://www.uniud.it/it/ateneo-uniud/elezioni-uniud/uniud-elezioni-studentesche/"
                     "documenti-elezioni-studentesche-2025/proclamazione_firmata.pdf")
    elezioni = [
        {"anno": 2025, "organo_id": "org-sa", "aventi_diritto": 14534, "votanti": 2742,
         "schede_bianche": 61,
         "liste": [{"nome": "NEXT UniUd", "voti": 1548, "seggi": None},
                   {"nome": "UDU Udine - Unione degli Universitari", "voti": 1007, "seggi": None},
                   {"nome": "EnoUniUD", "voti": 126, "seggi": None}],
         "eletti_ufficiali": [{"nome": "FRACCHIA Tobia", "lista": "NEXT UniUd", "preferenze": 732},
                              {"nome": "BARBARIOL Martina", "lista": "NEXT UniUd", "preferenze": 586},
                              {"nome": "MIELE Daniel", "lista": "UDU Udine - Unione degli Universitari",
                               "preferenze": 291}],
         "fonte": fonte, "fonte_eletti": proclamazione,
         "note": "votanti = schede scrutinate; seggi da ricavare con l'art. 34 del regolamento elettorale"},
        {"anno": 2025, "organo_id": "org-cda", "aventi_diritto": 14534, "votanti": 2690,
         "schede_bianche": 82,
         "liste": [{"nome": "NEXT UniUd", "voti": 1596, "seggi": None},
                   {"nome": "UDU Udine - Unione degli Universitari", "voti": 1012, "seggi": None}],
         "eletti_ufficiali": [{"nome": "CANDUSSIO Lorenzo", "lista": "NEXT UniUd", "preferenze": 430},
                              {"nome": "CHIARUTTINI Elena", "lista": "UDU Udine - Unione degli Universitari",
                               "preferenze": 329}],
         "fonte": fonte, "fonte_eletti": proclamazione,
         "note": "votanti = schede scrutinate; seggi da ricavare con l'art. 34 del regolamento elettorale"},
        {"anno": 2025, "organo_id": "ardis", "organo": "Comitato degli studenti ARDiS",
         "aventi_diritto": None, "votanti": 2696, "schede_bianche": 83,
         "liste": [{"nome": "NEXT UniUd", "voti": 1562, "seggi": None},
                   {"nome": "UDU Udine - Unione degli Universitari", "voti": 1051, "seggi": None}],
         "eletti_ufficiali": [{"nome": "FIORAVANTI Mattia", "lista": "NEXT UniUd", "preferenze": 344},
                              {"nome": "BEVILACQUA Emma", "lista": "NEXT UniUd", "preferenze": 343},
                              {"nome": "MARANGONI Giacomo", "lista": "UDU Udine - Unione degli Universitari",
                               "preferenze": 371}],
         "fonte": fonte, "fonte_eletti": proclamazione,
         "note": "aventi diritto non verificati per ARDiS; seggi da ricavare"},
    ]

    d = out / "studenti"
    for nome, dati in [("organi.json", organi), ("rappresentanti.json", rappresentanti),
                       ("sedute.json", sedute), ("punti.json", punti), ("posizioni.json", posizioni),
                       ("consultazioni.json", consultazioni), ("questionari.json", questionari),
                       ("azioni.json", azioni), ("segnalazioni.json", segnalazioni),
                       ("elezioni.json", elezioni)]:
        scrivi(d, nome, dati)
    ritardo = sum(1 for s in sedute
                  if (date.fromisoformat(s["data"]) - date.fromisoformat(s["documenti_inviati_il"])).days
                  < next(o for o in organi if o["id"] == s["organo_id"])["giorni_invio_documenti"])
    return {"sedute": len(sedute), "sedute_documenti_in_ritardo": ritardo, "punti": len(punti),
            "posizioni": len(posizioni), "consultazioni": len(consultazioni)}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seme", type=int, default=2627)
    ap.add_argument("--anomalie", action="store_true",
                    help="stampa l'elenco dei casi difettosi inseriti (per il docente)")
    args = ap.parse_args()
    rnd = random.Random(args.seme)
    anomalie, cp = civic_points(rnd, QUI)
    st = studenti(rnd, QUI)
    print("Civic Points:", cp)
    print("Partecipazione studentesca:", st)
    if args.anomalie:
        print("Casi difettosi inseriti:")
        for a in anomalie:
            print(" -", a)


if __name__ == "__main__":
    main()
