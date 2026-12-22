# Les règles du site

Nos adhérents ont tous les âges, et certains utilisent un lecteur d’écran. Ces règles valent pour
chaque page, ancienne ou nouvelle.

## Écriture

- Une espace insécable précède les deux-points, le point-virgule, le point d’exclamation, le point
  d’interrogation et le signe de l’euro. Elle se place aussi à l’intérieur des guillemets.
- Une date s’écrit en toutes lettres, comme «&nbsp;jeudi 7 janvier 2027&nbsp;» ou «&nbsp;lundi 1er
  février 2027&nbsp;». Elle est dans un élément `<time>`, avec son attribut `datetime`.
- Une heure s’écrit avec un «&nbsp;h&nbsp;» entre deux espaces insécables, comme
  «&nbsp;17&nbsp;h&nbsp;30&nbsp;». Une heure ronde s’écrit sans minutes&nbsp;:
  «&nbsp;18&nbsp;h&nbsp;», jamais «&nbsp;18&nbsp;h&nbsp;00&nbsp;» ni «&nbsp;18:00&nbsp;».
- Un nom s’accorde avec son nombre&nbsp;: «&nbsp;Il manque 1 bénévole&nbsp;», «&nbsp;Il manque 2
  bénévoles&nbsp;».
- Quand il ne manque personne, ou quand il y a plus de monde que prévu, on écrit «&nbsp;L’équipe est
  complète&nbsp;», jamais un zéro ni un nombre négatif.

## Vie privée

- Une page publique montre le prénom et l’initiale du nom, comme «&nbsp;Élodie V.&nbsp;». Elle ne
  montre jamais le nom entier ni l’adresse e-mail.
- Une personne est reconnue à son adresse e-mail. Deux personnes peuvent avoir le même prénom et la
  même initiale.

## Pages, listes et tableaux

- Le site fonctionne sans JavaScript.
- Chaque page du site est dans le menu, sauf celles d’une distribution. Le lien de la page ouverte
  porte `aria-current="page"`.
- Une liste de toutes les personnes suit l’ordre alphabétique des prénoms, sans tenir compte des
  accents ni des majuscules, comme Denis, Élodie, Farid.
- Des valeurs à comparer sont dans un tableau, avec un titre dans `<caption>`. Chaque en-tête de
  colonne est un `<th scope="col">`, et le premier élément de chaque ligne un `<th scope="row">`.

## Formulaires

- Chaque champ a une étiquette visible, dans un élément `<label>` relié au champ.
- Un champ ajouté à un formulaire est facultatif, sauf demande contraire. Son étiquette se termine
  alors par «&nbsp;(facultatif)&nbsp;».
- Une heure se saisit dans un champ `type="time"`.
- Une saisie refusée renvoie la page avec le code 422 et garde ce qui a été tapé. Le message est
  dans un élément `role="alert"`. Le champ porte `aria-invalid="true"`, et son `aria-describedby`
  désigne le message.
- Une saisie acceptée renvoie vers une page (code 303), qui la confirme dans un élément
  `role="status"`.

## Données

- Un changement de la base passe par une nouvelle migration Alembic. Une migration déjà ajoutée ne
  change plus.
- Une migration garde les données déjà là. Une inscription plus ancienne, sans la nouvelle
  information, continue de s’afficher, sans mot vide de sens comme «&nbsp;None&nbsp;».

## Code

- Le code et ses commentaires sont en anglais, les textes des pages en français.
- Un changement vient avec ses tests. Les commandes de la partie «&nbsp;Vérifier&nbsp;» du
  [README](README.md) passent.
- Une nouvelle dépendance doit être vraiment nécessaire.
