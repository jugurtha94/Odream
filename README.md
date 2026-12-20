# PARALLÈLE — L'Éveil

## Visite privée de la propriété

Double-cliquer sur Jouer.cmd dans Odream. La fenêtre démarre sur la terrasse, de nuit. Après le spectacle, tourner à gauche et baisser les yeux. Suivre la terrasse en L. La porte A est sur le côté du salon, B sur la façade. Viser le cadre et presser E au moment où le nom apparaît. Si le battant bute sur le personnage, reculer. Traverser le salon puis choisir la porte du fond vers le couloir. À gauche, visiter les chambres et les sanitaires. À droite, franchir C et sortir du hall par la porte Cour. Alt + F4 ferme le jeu.

| Action | Commande |
| --- | --- |
| Marcher | ZQSD ou WASD |
| Regarder | Souris ou flèches |
| Accélérer | Maj |
| Ouvrir ou fermer la porte | E |
| Lampe | F |
| Comparer jour et nuit | N |
| Retour au départ | R |
| Suspendre la marche et libérer la souris | Échap |
| Fréquence d’affichage ou capture | F3 ou F12 |

Les images originales restent privées. Garder une sauvegarde locale de References, assets et Captures, exclus de Git. Voir JOURNAL.md pour les tests, les approximations et la reprise. La validation de la maison reste ouverte.

## Reproduction sous Windows

Le lanceur utilise Python 3.12 du cache Codex et Panda3D dans runtime. Ce dossier dépend de cet environnement. Sur un autre PC, installer Python 3.12 x64 et placer les cinq fichiers privés initiaux et les sept références complémentaires dans References/Maison_Algerie avec les noms du cahier des charges. Depuis la racine, utiliser les commandes suivantes avec ce Python.

```powershell
python -m pip install --target runtime panda3d==1.10.15
python -m pip install Pillow numpy
python prepare.py
.\Jouer.cmd --capture
python review.py
.\Jouer.cmd
```

prepare.py génère localement les textures et le son. model.py et outside.py construisent la scène, le cache assets/site.bam et les ombres. game.py gère le jeu et les caméras. test_play.py lance le trajet automatisé en fenêtre et nécessite le premier plan. La comparaison dans Captures utilise 01 à 05, puis 06 pour la terrasse, 07 pour la vue du dessus et 08 pour la façade de nuit.

## Cible de production

Aucune installation supplémentaire nécessaire pour cet essai local. Pour une future migration, installer le lanceur Epic Games, se connecter, ouvrir Unreal Engine puis Bibliothèque, ajouter une version UE5 et choisir Installer selon le [guide Epic](https://dev.epicgames.com/documentation/fr-fr/unreal-engine/install-unreal-engine). Pour la modélisation, prendre l’installateur Windows x64 sur [Blender](https://www.blender.org/download/). Aucune migration ni compilation Unreal réalisée. Tester le coût du rendu sur la machine cible avant de retenir Lumen.

 
## Séquence jouable du convoi à la chambre

Depuis Jouer.cmd, rester sur la terrasse et lever le regard. Le temps avance pendant que la fenêtre a le focus. Le convoi démarre à 10 s et entre progressivement dans le champ de vision. La grande soucoupe arrive à 55 s et se stabilise à 1 min 11. Les six modèles du convoi défilent par vagues pendant toute la visite et jusqu’à la fin de la montée. Gagner la cour par le salon, le couloir et le hall. Si le joueur y est déjà, la montée commence à la stabilisation. La rue et la terrasse restent hors de la zone. La montée dure 16 s. Regarder derrière soi et vers le bas pour voir la maison.

J avance successivement à 10 s, 32 s et 54 s. Trois pressions au départ permettent donc de voir directement l’arrivée. R relance le rêve depuis le début. Échap suspend la séquence. En apesanteur, ZQSD ou WASD pour flotter, Espace pour monter et Maj pour descendre. Approcher la sphère bleue puis appuyer sur E pour entrer en contact.

test_fleet.py vérifie le déroulement et enregistre sept captures. test_window.py teste la marche, la porte et l’ascension en fenêtre avec attente abrégée. Il exécute six pas de simulation par image. Les fichiers fleet.py, fleet.vert et fleet.frag gèrent les vaisseaux et la montée. Les sons sont générés localement au premier lancement avec NumPy.

## Intérieur du niveau habité

Voir Captures/PlanInterieur.png dans le sens du croquis. Le tracé indique deux trajets possibles. Le plan antérieur Plan.png est obsolète. Le fichier interior.py contient les murs, les portes et le mobilier. Les matières sont tirées des images privées couloir.jpeg, porte_couloir_C.jpeg et salon.png. Pour renouveler les textures intérieures, exécuter python -c "import game;game.home.textures()". test_rooms.py contrôle les trajets et la circulation. plan_rooms.py produit la vue en coupe.

## Le signal de la vallée

F6 depuis la propriété permet d’essayer la suite directement dans la soucoupe. Flotter vers la sphère avec Z et presser E à moins de 2 m. Lire les cinq fragments en avançant avec E. Le dernier E donne les commandes du vaisseau.

Viser à la souris. E identifie le contact dans le cercle. Un pilote humain est protégé par le verrouillage de tir. Deux impulsions au clic gauche désarment chaque copie. Attendre 0,35 s entre tirs. Lors d’une alerte, se décaler avec ZQSD ou maintenir Espace jusqu’à l’impact. Le bouclier et les armes partagent l’énergie. Relâcher Espace pour recharger. E rejoue le combat après victoire ou défaite. R recommence depuis la terrasse.

Le premier indice clôt la mission. La recherche de la station n’est pas encore jouable. La voix de la sphère utilise assets/appel.wav, généré sur le PC. Sans ce fichier le texte reste disponible. Test de régression avec python test_chapter.py.
