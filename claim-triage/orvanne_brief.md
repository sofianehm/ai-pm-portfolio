# Orvanne : dossier de départ ClaimTriage

> Entreprise, personnes et chiffres entièrement fictifs. Données : direction des sinistres, 12 mois à fin septembre 2026, habitation et auto.

## 1. La demande

**Hélène Carpentier, directrice des sinistres (sponsor)**

> « 80 % de nos déclarations sont simples. Ce qui nous ralentit, c'est la lecture et la ressaisie : des gens qualifiés recopient des emails. Je veux que 60 % des déclarations soient réglées sans gestionnaire d'ici fin 2027, en commençant par les montants inférieurs à 1 000 €. »

## 2. Les volumes

### Par type de sinistre

| Type | Déclarations par an | Part | Montant moyen réglé | Délai moyen jusqu'au règlement | Dossiers simples* |
| --- | ---: | ---: | ---: | ---: | ---: |
| Accident de la circulation | 16 500 | 33 % | 2 100 € | 38 j | 4 % |
| Dégât des eaux | 12 500 | 25 % | 1 400 € | 31 j | 14 % |
| Bris de glace | 11 000 | 22 % | 450 € | 9 j | 62 % |
| Autre | 5 000 | 10 % | 900 € | 24 j | 15 % |
| Vol | 4 000 | 8 % | 2 600 € | 45 j | 0 % |
| Incendie | 1 000 | 2 % | 11 000 € | 90 j | 0 % |
| **Total** | **50 000** | **100 %** | | | |

\* Définition interne : un seul sinistre, pas de tiers, moins de 1 000 €, contrat actif, pièces complètes dès la déclaration.

### Par canal

| Canal | Déclarations par an | Part | Lecture et saisie par dossier | Forme de la déclaration |
| --- | ---: | ---: | ---: | --- |
| Email | 19 000 | 38 % | 15 min | Texte libre, pièces jointes |
| Formulaire web ou app | 17 000 | 34 % | 2 min | Champs déjà structurés, plus une description libre |
| Téléphone | 8 000 | 16 % | 15 min | Le gestionnaire saisit pendant l'appel |
| Courrier scanné | 6 000 | 12 % | 18 min | Image, parfois manuscrite |

Le numéro de contrat est absent de 35 % des emails.

## 3. Le parcours actuel

### L'ouverture du dossier : 25 minutes en moyenne

| Étape | Ce que fait le gestionnaire | Temps moyen |
| --- | --- | ---: |
| 1. Lire | Comprendre ce qui s'est passé | 4 min |
| 2. Saisir | Recopier les informations dans l'outil sinistres | 7 min |
| 3. Rattacher | Retrouver le contrat et l'assuré | 3 min |
| 4. Vérifier | Garantie, franchise, délai de déclaration | 4 min |
| 5. Orienter | Dossier simple, expert, recours contre un tiers, cellule fraude | 2 min |
| 6. Relancer | Demander les pièces manquantes | 5 min |

Coût complet d'un gestionnaire : 42 € de l'heure. L'instruction et le règlement ne sont pas compris dans ces 25 minutes.

### Le délai : 30 jours en moyenne, de la déclaration au règlement

| Phase | Durée moyenne |
| --- | ---: |
| Attente avant ouverture | 3 j |
| Ouverture du dossier | 1 j |
| Attente des pièces manquantes | 11 j |
| Expertise et instruction | 13 j |
| Règlement | 2 j |

46 % des dossiers sont incomplets à l'ouverture.

### La qualité actuelle

Audit interne de 600 dossiers ouverts par des gestionnaires : 27 contiennent au moins une erreur de saisie.

| Champ erroné | Dossiers |
| --- | ---: |
| Type de sinistre | 12 |
| Montant estimé | 8 |
| Date de survenance | 7 |
| Contrat rattaché | 4 |

Un dossier peut contenir plusieurs erreurs.

## 4. Les entretiens

### Thomas Lebrun, gestionnaire sinistres, 9 ans d'ancienneté

> « Lire un email, ce n'est pas difficile. Ce qui m'use, c'est de recopier, puis de courir après les pièces. Je découvre souvent qu'il manque un devis quand j'ouvre le dossier, et l'assuré pense que tout est en ordre depuis une semaine. »

> « Les gens écrivent "samedi dernier", "dans les 800 euros je crois", et parfois ils racontent deux sinistres dans le même message. »

> « En 2023, on a eu un outil de lecture automatique. Il se trompait sans le dire, alors on revérifiait tout. Au bout de quatre mois, plus personne ne l'ouvrait. »

> « Une vitre cassée avec un autoradio à moitié arraché : je mets vol. Ma collègue met bris de glace. On n'a jamais tranché. »

### Mireille Astier, responsable de la fraude

> « On reçoit 1 900 alertes par an, 410 fraudes confirmées, 3 100 € en moyenne. Une fois l'argent parti, on en récupère un tiers. »

> « Si vous annoncez un paiement automatique sous 1 000 €, je verrai arriver des dossiers à 950. »

> « Aujourd'hui, le premier filtre, c'est un gestionnaire qui trouve une histoire bizarre. Personne ne l'écrit nulle part. Si vous le retirez, vous ne verrez pas ce que vous avez perdu. »

> « Un dossier rattaché au mauvais contrat, c'est aussi un client qui reçoit les informations d'un autre. »

### Julien Faure, assuré, dégât des eaux en mai 2026

> « J'ai envoyé un email le lundi. Douze jours plus tard, on m'a écrit qu'il manquait le devis du plombier. Je l'avais, il fallait juste me le demander. »

> « Au total, six semaines. Le plus pénible, c'était de ne pas savoir où ça en était. »

> « Que ce soit une machine qui lise, ça m'est égal. Mais si on me dit non, je veux parler à quelqu'un. »

## 5. Les contraintes

| Domaine | Contrainte |
| --- | --- |
| Système sinistres | Un dossier peut être créé par API. Un règlement exige la validation d'un gestionnaire dans l'outil ; le CTO estime à 9 mois les travaux pour lever ce verrou. |
| Décision | Aucun refus d'indemnisation sans décision humaine (règle interne, prise au regard de l'article 22 du RGPD). |
| Données | Données personnelles hébergées dans l'Union européenne. Dommages corporels exclus, car ils comportent des données de santé. |
| Contrats | Déclaration sous 5 jours ouvrés, 2 en cas de vol. |
| Franchises | 75 € pour un bris de glace. 350 € pour un vol ou une tentative, avec dépôt de plainte obligatoire. |
| Pics | Jusqu'à 4 fois le volume habituel la semaine d'une tempête. |
| Budget | 180 000 € la première année, construction et exploitation comprises. |
| Calendrier | Un premier résultat visible en 6 mois. |

## 6. Ce que le dossier ne contient pas

- Le coût complet de chaque type d'erreur : il sera fourni à l'étape 5.
- La règle pour une tentative de vol : elle sera écrite à l'étape 2.
