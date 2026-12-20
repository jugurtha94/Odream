# État de production · 18 décembre 2026

Jalon 0 effectué. Jalon 1 soumis à vérification spatiale. Éléments du jalon 2 intégrés pour juger l’ambiance. Jalon 3 suspendu jusqu’à validation de la maison.

## Audit

Dossier Git initialement vide. Documents lus et copiés depuis Temp. Les cinq copies JPEG ont les mêmes empreintes SHA-256 que les originaux. Le fichier download a fourni la base du .gitignore. Aucun envoi de photos ni achat. Windows, Core i7-8565U, 15,8 Gio de RAM, UHD 620, pilote 30.0.101.1338, environ 140 Gio libres à l’audit. Unreal, Epic Games Launcher, Blender, Visual Studio et compilateur MSVC non trouvés dans les emplacements vérifiés. Choix réversible de Panda3D avec OpenGL et GLSL, sans HTML.

## Relevé et hypothèses

Repère en mètres. Depuis la rue, +X va à droite, +Y monte vers la cour. La façade 03 suggère environ 14 m par 9 m à la corniche, avec quatre baies en bas, les loggias alternées et une descente centrale. La vue 02 confirme le pignon, les ouvertures hautes et le portail à droite. Les deux battants sont fixes. La profondeur de 11 m et le dénivelé de 3,2 m sont estimés. La vue 05 situe le jardin entre le flanc et l’allée. Terrasse supposée de 3 × 5,3 m, départ à (13,54 m, 7,44 m), yeux à 1,64 m du sol. Axe de porte à gauche, ouverture vers la cour. Ces choix et l’étendue de la cour restent à confirmer.

Sur 01 la cuve est à gauche derrière un mur couvert de lierre. L’éclairage frontal est approché par la lampe dans la capture. Les deux voitures de la cour sont absentes. Aucune voiture de rue ou de garage modélisée à ce stade. Le cadrage 04 utilise la photographie de la vallée sur une surface courbe répétée. L’orientation de la vallée par rapport à la rue est incertaine.

## Contrôles et écarts

1. Première série dans Captures/v1.jpg. Poteau devant la sortie, plafond trop long, crépi traversé de câbles reproduits. Poteau retiré, toiture reculée et prélèvements de matière revus.
2. Deuxième série dans Captures/v2.jpg. Correction des surfaces superposées, de la cuve en double, de la direction des battants et du cadrage de l’allée.
3. Dernière passe dans Captures/check.jpg. Ombres de sol précalculées, feuillage plus ajouré, suppression d’une ligne sur la vallée. Plan annoté dans Captures/Plan.png, feuillage masqué pour la lecture. Comparaisons dans Facade.jpg et Acces.jpg.

Deux essais réels en fenêtre 1280 × 720, marche automatisée, ouverture à 90° et arrivée à Y = 12,86 m. Environ 60 i/s sur ce court trajet synchronisé, sans mesure longue. Moteur audio actif, quatre boucles signalées en lecture, mixage non vérifié à l’oreille. Test de trajectoire numérique jusqu’à la rue par incréments de 3,5 cm maximum, porte fermée bloquante et contrôle du dénivelé. Huit vues rendues hors écran sur le même moteur. Pas de test humain des touches ou du ressenti.

## Problèmes connus et reprise

La vue 02 manque encore de profondeur côté pignon. Le premier plan de 03 est simplifié et les garages restent fermés ou représentés par une surface sombre. Le mur de 05, les massifs de 01 et les matériaux ont des répétitions visibles. Arbres à feuillage sur plans croisés, horizon sans parallaxe, ombres statiques et éclairage local approximatif. Sons de synthèse, aucune prise de son du lieu. Seule la porte de terrasse est interactive. Les collisions sont des volumes simplifiés, le jardin planté, les escaliers latéraux et les intérieurs ne sont pas parcourables. Pas de photoréalisme validé.

Prochaine étape après retour du propriétaire sur le plan et la sortie de terrasse, corriger ensemble géométrie et collisions, vérifier les angles avec de nouvelles mesures, puis relancer les comparaisons. Ne pas figer la scène ni lancer le convoi avant validation.

## 18 décembre 2026 · Suite autorisée par le propriétaire

Travail dans la copie du Bureau uniquement. La demande de poursuivre remplace la suspension du jalon 3, sans figer les proportions de la maison. Cinq courriers, modulation de lumière et du son, arrivée, attente, aspiration, chambre circulaire et apesanteur intégrés. Coques, panneaux, anneaux et sons créés pour le jeu. Aucun téléchargement supplémentaire.

Tests hors écran avec contrôle de la chronologie, absence de déclenchement sur la terrasse, entrée anticipée, porte, montée continue sur 960 pas, plafond, pause, raccourcis et remise à zéro. Essai automatique en fenêtre avec avance de la chronologie avant la montée, 1 345 images, moyenne 58,8 i/s en 1280 × 720 sur UHD 620. Arrivée à 38,99 m, porte à 90 degrés. Trois pistes signalées en lecture, mixage non vérifié à l’oreille. Temps complet de trois minutes non chronométré en temps réel.

Corrections après captures : prolongement du terrain, poussières animées plus petites, réduction de l’éclairage sur la maison et filtrage des stries de coque. Depuis les airs les limites de la rue et les textures répétitives restent visibles. Les modèles et le champ lumineux sont stylisés. La chambre est une première version sans sphère, voix ou suite narrative. Le prochain jalon narratif est le contact avec la sphère.

## Visite intérieure

Implantation du niveau habité, quinze ouvertures interactives avec sélection par le regard, deux accès vitrés au salon et porte C avec imposte. Le salon, le couloir et le hall remplacent le raccourci direct. Vérification des empreintes SHA-256 de fleet.py, fleet.vert, fleet.frag et assets/gate.png inchangées. Le cadrage du départ change avec la terrasse. Références et captures gardées localement.

test_rooms.py a vérifié A puis B séparément, la traversée du salon, la porte C, la sortie et le début de la montée. Grille de 10 cm avec portes ouvertes pour les six chambres, le balcon, la salle de bain, les WC et la cuisine. Test de séquence test_fleet.py réussi. Après correction du débattement de C, test_window.py a franchi A, le salon, C et la cour puis atteint 38,99 m en 1 810 pas accélérés en fenêtre sur UHD 620. Capture ApresVisite.png. Aucune mesure de fluidité en temps réel sur cette révision. Reste à confirmer les dimensions de cuisine et de hall, le sens des battants et le mobilier hors références. Les surfaces vitrées A/B sont simulées par les croisillons et des ouvertures sans reflet.

## Chapitre jouable · Le signal de la vallée

La terrasse, la sphère et le combat ont des messages contextuels. Après le contact, cinq fragments racontent le lien au vaisseau. Une patrouille authentique et trois copies traversent la vallée. Le système bloque les tirs non identifiés et les tirs amis. Le premier indice est un appel commun à une station dont la position reste inconnue. La bague, les vingt ans de construction et cet indice sont des ajouts narratifs révisables.

chapter.py, orb.frag et valley.frag contiennent la nouvelle séquence. Tests hors écran de proximité, analyse, verrouillage, bouclier, défaite, reprise, victoire et réinitialisation. Régression test_rooms.py et test_fleet.py réussie. Vol local limité, horizon photographique répété, modèles stylisés, aucune poursuite de la station pour le moment. Les souvenirs sont écrits, seule la sphère est vocalisée.

## Convoi continu

Départ à 10 s, arrivée à 55 s et stabilisation à 71 s. Six modèles recyclés sur trois trajectoires, dont un croissant ambre, une couronne violette et une nef verte. Les couloirs de vol se décalent pendant la montée. Le son et l’éclairage du convoi s’estompent à l’entrée dans la chambre. Vérification hors écran de l’attente par échantillons d’une seconde sur une heure simulée, des raccourcis, de la montée et du chapitre suivant.
