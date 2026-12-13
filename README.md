# Informatica, Diritto e Società 2026-27 — materiali per i progetti

Corso di Informatica, Diritto e Società, Università degli Studi di Udine · Prof. Paolo Coppola

Questo repository raccoglie quello che serve per i progetti d'esame. I progetti si sviluppano nei repository personali creati dal modello [progetto-modello](https://github.com/ides-uniud-2627/progetto-modello).

## Contenuto

| Percorso | Cosa contiene |
| --- | --- |
| [`CATALOGO.md`](CATALOGO.md) | Il catalogo dei progetti: regole comuni, consegne, schede di tutti i progetti e dei moduli, formato comune dei dati. |
| [`progetti/grafo-delle-leggi.md`](progetti/grafo-delle-leggi.md) | Le specifiche complete del progetto «Il grafo delle leggi italiane». |
| [`fonti/Coppola-Civic-Points-iCities2019.pdf`](fonti/Coppola-Civic-Points-iCities2019.pdf) | Il paper che descrive Civic Points, riferimento per i moduli di quella famiglia. |
| [`dati-simulati/`](dati-simulati/) | I dati simulati per i moduli di Civic Points e della partecipazione studentesca, e lo script che li genera. |

## Dati simulati

I file seguono il formato descritto nella sezione «Formato comune dei dati» del catalogo.

- `dati-simulati/civic-points/`: comune, cittadini, organizzatori, attività, presenze, registro dei punti, regole, votazione.
- `dati-simulati/studenti/`: organi, rappresentanti, sedute, punti all'ordine del giorno, posizioni, consultazioni, questionari, azioni, segnalazioni (modulo 3), elezioni.

Tutti i dati sono simulati, tranne `studenti/elezioni.json`, che riporta i risultati veri delle elezioni studentesche Uniud 2025 (Senato accademico e Consiglio di amministrazione), con la fonte indicata nel file.

I dati simulati contengono apposta alcuni casi difettosi, del tipo descritto nel catalogo: uno strumento fatto bene li deve trovare.

Per rigenerarli (serve solo Python 3, nessuna libreria esterna):

```
cd dati-simulati
python3 genera_dati.py
```

Lo script usa un seme fisso: rieseguito, produce sempre gli stessi file. Con `--seme N` si ottiene una variante diversa.

## Licenze

- Testi del catalogo e delle specifiche: CC BY 4.0.
- Script: MIT.
- Dati simulati: CC0, liberamente riutilizzabili.
- I dati dei progetti che usano fonti pubbliche (Normattiva, OpenCUP, ANAC, ParteciPa, Pabulib e altre) seguono la licenza della fonte, che ogni progetto deve indicare nel proprio README.
