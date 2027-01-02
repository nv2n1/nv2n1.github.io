---
title: "xtel(1)"
name: "xtel"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtel/"
description: "xtel est un émulateur de Minitel 1B/2 ou TVR (Télétel Vitesse Rapide destiné à X11R4/R5/R6 ."
---

<h2>NOM</h2>
<p>xtel - Emulateur MINITEL</p> <h2>SYNOPSIS</h2>
<pre><code>xtel [-petit] [-ng] [-br] [-low] [-e] [-serveur serveur_xtel] [-service service_xtel] [options_standards Xt] [fichier_videotex]</code></pre><h2>DESCRIPTION</h2>
<p><i>xtel</i> est un émulateur de Minitel 1B/2 ou TVR (Télétel Vitesse Rapide destiné à X11R4/R5/R6 . Il permet de plus la sauvegarde et le décodage hors-ligne de pages vidéotex. Ce client fonctionne sur écran couleur, niveaux de gris ou bien monochrome.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ng</b></dt> 
<dd>Niveaux de gris : dans le cas d'un écran couleur, on utilise des niveaux de gris et non pas des couleurs (comme sur le vrai Minitel).</dd> 
<dt><b>-petit</b></dt> 
<dd>Petit ecran : la taille de l'écran d'émulation est de 320 x 250 pixels. Cela tient moins de place mais c'est peu lisible dans le cas d'un écran monochrome de taille courante (15&quot; ou 16&quot;).</dd> 
<dt><b>-serveur</b></dt> 
<dd>Nom de la machine serveur (supportant xteld). On peut également spécifier le nom du serveur par la ressource <b>serveur</b> .</dd> 
<dt><b>-service</b></dt> 
<dd>Nom du service de <i>/etc/services</i> a utiliser. On peut également spécifier le nom du service par la ressource <b>nomService</b> .</dd> 
<dt><b>-br</b></dt> 
<dd>Permet de spécifier la présence du bouton <i>Raccrocher</i> dans le popup-menu du clavier Minitel (utilise si le modem ne gère pas le signal DCD).</dd> 
<dt><b>-low</b></dt> 
<dd>Supprime l'affichage des jolis boutons (et limite la consommation mémoire).</dd> 
<dt><b>-e, --exec-procedure</b></dt> 
<dd>Nom de la procédure a démarrer au lancement de XTel. Cette procédure doit être définie dans le fichier <i>$HOME/.xtel/procedures</i> (ou <i>$HOME/.xtelproc</i> par compatibilité).</dd> 
<dt><b>-private</b></dt> 
<dd>Force l'utilisation d'une colormap privée (à utiliser dans le cas d'un nombre insuffisant de couleurs disponible dans la colormap par défaut).</dd>
</dl> <h2>UTILISATION</h2>
<p>Après lancement du programme, on peut sélectionner 3, 4, 5 ou 6 menus déroulants en haut de la fenêtre.</p>
<p>Le menu <b>Fichier</b> contient les entrées :</p>
<p><i>Charge l'enregistrement</i> <br/> Charge un enregistrement en mémoire (il sera exploité grâce à la fonction <i>lecteur</i> du menu suivant) .</p>
<p><i>Sauve l'enregistrement</i> <br/> Sauve ce qui a été enregistré sur un fichier.</p>
<p><i>Imprime</i> <br/> Imprime la page courante.</p>
<p><i>Quitte</i> <br/> Quitte le programme.</p>
<p>Le menu <b>Enregistrement</b> Permet de controler l'enregistrement des pages Vidéotex. Il contient les entrées :</p>
<p><i>Nouvel enregistrement</i> <br/> Initialise la zone d'enregistrement (ce qui était enregistré est perdu).</p>
<p><i>Demarre</i> <br/> Valide l'enregistrement, tout ce qui est affiché sur l'écran est sauvé en memoire.</p>
<p><i>Arrête</i> <br/> Stoppe l'enregistrement</p>
<p><i>Lecteur</i> <br/> Appele le lecteur d'enregistrement (fonction magnétoscope). Les fonctions du lecteur sont :</p>

<pre>|&lt;&lt;        Début de page
&lt;&lt;         Page précédente
[]         Stop
&gt;          Lecture
&gt;&gt;         Page suivante	</pre>
<p>Le lecteur permet de suspendre la lecture sur le caractères <i>Form Feed</i> (qui représente un changement de page en Vidéotex) ou bien la commande <i>SUITE</i> souvent utilisée pour afficher les informations suivantes. Les deux conditions peuvent être combinées (SUITE ou FF). La valeur par défaut est <i>&quot;Pas d'arrêt&quot;</i>, il faut cliquer sur cette chaine pour définir une condition d'arrêt.</p>
<p>Le menu <b>Services</b> est créé au début en interrogeant le démon <i>xteld</i> . Dans le cas ou le modem est un Minitel 1/1B, ce menu n'est pas affiché (l'utilisateur compose a la main). Pour établir la connexion avec le service, il faut OBLIGATOIREMENT utiliser le bouton CONNEXION/FIN de XTEL (et non celui du Minitel). Par contre, on peut libérer la ligne en utilisant le bouton CX/FIN du Minitel.</p>
<p>Le menu <b>Procédures</b> est créé si le fichier <i>$HOME/.xtel/procedures</i> (ou <i>$HOME/.xtelproc</i>) existe. Il permet de definir des procedures d'interrogation de serveurs Télétel (composition puis envoi automatique de chaines ou de touches Minitel sur reconnaissance d'un texte particulier).</p>
<p>Dans le cas ou le modem est un M1/M1B, l'utilisateur devra composer à la main le numéro du service et sélectionner la procédure pour établir la connexion (au lieu d'utiliser le CONNEXION/FIN).</p>
<p>La syntaxe du fichier <i>procedures</i> est la suivante :</p>

<pre>procedure nom_de_procédure
service numéro_de_service
liste_de_commandes
</pre><p>Les commandes disponibles sont les suivantes avec les raccourcis (une lettre) entre parenthèses. Les raccourcis choisis font en sorte que les fichiers déja ecrits avec une version antérieure soient compatibles.</p>

<pre>	waitfor	chaine_de_caractères	(A)
	transmit chaine_de_caractères	(E)
	record on/off			(R)
	write nom_de_fichier		(W)
	hangup				(H)
	exit				(X)</pre><p>Pour émettre des commandes Minitel (ENVOI, RETOUR, etc), on utilise la syntaxe suivante dans la chaine à émettre :</p>

<pre>	ENVOI                 \A
	RETOUR                \B
	REPETITION            \C
	GUIDE                 \D
	ANNULATION            \E
	SOMMAIRE              \F
	CORRECTION            \G
	SUITE                 \H
	CONNEXION_FIN         \I</pre><p>Par exemple :</p>

<pre>P Ficheux
S 3611
waitfor reste
record on
transmit FICHEUX\H\HBORDEAUX\A
waitfor Suite
write /tmp/f.vdt
record off
exit
</pre><p>Par exemple, la procédure <i>Ficheux</i> recherche le numéro de l'abonne FICHEUX sur l'annuaire électronique, enregistre le résultat dans le fichier <i>/tmp/f.vdt</i> et sort de <i>XTel</i>.</p>

<p>Le menu <b>Protocoles</b> permet d'utiliser des protocoles pour télécharger des fichiers à travers XTel. Ce menu existe si le fichier <i>$HOME/.xtel/protocols</i> (ou <i>$HOME/.xtelproto</i>) existe.</p>
<p>La syntaxe du fichier <i>protocoles</i> est la suivante :</p>

<pre>Nom_de_protocole,Nom_de_la_commande
</pre><p>La commande correspond à un exécutable permettant de gérer le protocole spécifié, par exemple:</p>

<pre>Z-Modem,/usr/bin/rz
</pre><p>La commande doit utiliser <b>stdin/stdout</b> pour ses entrées/sorties et afficher les messages eventuels sur <b>stderr</b>.</p>
<p>Le menu <b>Xtel</b> permet d'obtenir des informations sur la version et la configuration du programme.</p>
<p>L'emulation des touches du Minitel (Envoi, Retour, etc...) est realisée par un popup-menu accessible par <b>Bouton 2</b>. Les raccourcis clavier sont indiqués dans le menu. Ce meme menu permet de selectionner le mode d'émulation (Vidéotex, Télé-informatique ASCII, Télé-informatique français). A partir de la version 3.1, les touches sont également accessible directement en dessous de l'ecran Minitel (sauf si l'option <b>lowMemory</b> est activée).</p>
<p>XTEL fait de la reconnaissance de chaine de caractères dans la page Minitel, c'est à dire que l'on peut cliquer <b>directement</b> dans la page les chaines correspondant aux touches Minitel (Envoi, Retour, etc...) ou par défaut aux valeurs a saisir (<b>Bouton 1</b>).</p>
<p>On peut obtenir une approximation ASCII de la page courante sur la sortie standard en cliquant sur <b>Bouton 3</b>.</p> <h2>RESSOURCES</h2>
<p>XTEL utilise les ressources spécifiques suivantes :</p>
<dl> 
<dt><b>petiteFonte</b></dt> 
<dd>Spécifie la petite fonte (void option -petit)</dd> 
<dt><b>serveur</b></dt> 
<dd>Spécifie le serveur XTEL (void option -serveur)</dd> 
<dt><b>commandeImpression</b></dt> 
<dd>Spécifie la commande pour imprimer la page courante</dd> 
<dt><b>nomService</b></dt> 
<dd>Spécifie le nom du service TCP (xtel, par defaut)</dd> 
<dt><b>boutonRaccrocher</b></dt> 
<dd>Spécifie la presence du bouton &quot;Raccrocher&quot;</dd> 
<dt><b>lowMemory</b></dt> 
<dd>Pas de jolis boutons</dd> 
<dt><b>privateColormap</b></dt> 
<dd>Force une colormap privée</dd>
</dl> <h2>VOIR AUSSI</h2>
<p>X(1) xteld</p> <h2>BUGS</h2>
<p>Le décodage des pages photographiques (TVR) est certainement incomplet. De plus l'allocation des couleurs sur un ecran 256 couleurs peut poser des problèmes en cas d'images JPEG affichées sur une même page.</p> <h2>FICHIERS</h2><pre>/usr/X11R6/lib/X11/app-defaults/XTel
/usr/X11R6/lib/X11/app-defaults/XTelm
$HOME/.xtel/procedures
$HOME/.xtel/protocols</pre><h2>COPYRIGHT</h2>
<p>Copyright 1991-98, LECTRA-SYSTEMES et Pierre FICHEUX</p> <h2>AUTEUR</h2>
<p>Pierre FICHEUX R&amp;D LECTRA-SYSTEMES ZI Marticot 33610 Cestas FRANCE</p>
