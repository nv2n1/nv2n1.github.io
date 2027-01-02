---
title: "xteld(8)"
name: "xteld"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xteld/"
description: "xteld est lancé par le super-démon inetd en cas d'utilisation de l'émulateur minitel xtel ."
---

<h2>NOM</h2>
<p>xteld - démon de l'émulateur Minitel XTEL</p> <h2>SYNOPSIS</h2>
<pre><code>xteld [-H] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><i>xteld</i> est lancé par le super-démon <i>inetd</i> en cas d'utilisation de l'émulateur minitel <i>xtel</i> . Si XTEL n'utilise pas le réseau (option NO_NETWORK à la compilation), le démon <i>xteld</i> doit être lancé lors de l'initialisation du système.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H</b></dt> 
<dd>HyperTerminal: permet l'utilisation du logiciel HyperTerminal 3.0/4.0 (Private Edition) comment client à la place de &quot;xtel&quot; <p><b>-v</b> <br/> Affiche la version et quitte</p>  </dd>
</dl> <h2>UTILISATION</h2>
<p><i>xteld</i> utilise le fichier <b>&quot;/usr/X11R6/lib/X11/xtel/xtel.services&quot;</b> (sous Xfree86) qui contient la liste des services disponibles sous la forme :</p>
<p><i>[Nom du device,]</i> <i>Nom de l'entrée du menu</i> , <i>Numero de téléphone du service[:nom_service]</i> [, <i>login1[:login2...]</i> ]</p>
<p>à raison d'une ligne par service. Le premier champ (nom du device) définit un nom symbolique (ou <i>device</i>) pour les connexions à un standard donné (V.23, V32bis, TVR). Chaque device est associé à une configuration particulière de la ligne physique (vitesse, nombre de bits, parité) qui sera définie dans <i>xtel.lignes</i>. Si le premier champ a la valeur <i>@pipe</i>, cela signifie que l'accès au service se fait au travers d'une commande locale (dont le chemin absolu est precisé dans le dernier champ) par <i>pipe</i> Unix. On peut ajouter à cette commande le flag <i>:crlf</i> qui permet la conversion de CR en LF.</p>
<p>Si le premier champ a la valeur <i>@tcp</i>, l'accès au service se fait avec une connexion TCP. Les champs suivant contiennent respectivement le nom de l'entrée du menu puis le nom Internet du serveur puis le numéro de port ou le nom de service TCP (séparé du nom Internet par le caractère ':')</p>

<p>Si le premier champ a la valeur <i>@iminitel</i>, l'accès au service se fait avec une connexion PPP au numéro 3622. Les champs suivant contiennent respectivement le nom de l'entrée du menu puis le nom du script de connexion puis le numéro de port ou le nom de service TCP (séparé du nom Internet par le caractère ':')</p>
<p>Ce premier champ est <b>optionnel</b> ce qui permet en particulier de supporter l'ancienne syntaxe. A ce moment la, les fichier <i>xtel.services</i> et <i>xtel.lignes</i> <b>ne doivent pas</b> utiliser la nouvelle syntaxe (pas de mélange possible).</p>
<p>Si le dernier champ est absent, la connexion au service est permise à tous les utilisateurs, sinon elle est limitée à ceux dont les noms de login sont spécifiés sous la forme 'user@machine'. Si la machine n'est pas spécifiée, tous les utilisateurs portant le nom 'user' sont autorisés. La syntaxe '@machine' permet d'autoriser tous les utilisateur d'une machine donnée. Le nom d'utilisateur est ignoré dans le cas des connexion Window$ (<b>HyperTerminal</b>). On peut utiliser des caractères 8 bits pour le nom du service (1er champ), si le caractère ne peut être saisi directement, on pourra le représenter sous la forme d'un code octal \xyz . Si troisième champ est de la forme <i>numéro:nom_service</i>, cela signifie que l'accès est limité au service donné (ex: 3615:METEO).</p>
<p>Si les champs séparés pas des ':' sont de la forme :</p>

<pre>user1=delai
</pre><p>cela signifie que l'utilisateur pourra rester connecté au service pendant la durée précisée par le delai (en secondes). Si le nom d'utilisateur n'est pas présent, ce delai est alors valable pour tous les utilisateurs. Un délai de ce type doit être precisé en <b>avant</b> la définition des utilisateurs autorisés.</p><p><b>Exemple :</b></p>

<pre>v23,Annuaire électronique,3611,=180
v23,Télétel1,3613
v23,Télétel2,3614
tvr,Télétel TVR,3623
v23,Télétel3,3615,=60,user1@linuxbox:user2=120:user3:@pcwin
@pipe,Accès ondee,/usr/bin/telnet ondee
@pipe:crlf,Accès sidonie,/usr/bin/telnet sidonie
@tcp,Accès Minitel TCP/IP,minitel.fr:513
@iminitel,Accès I-Minitel,connect_iminitel:7516
v23,Direct,0</pre><p>Dans cet exemple le service, le service d'<i>Annuaire</i> est autorisé à tous pendant 180 secondes (tant que c'est gratuit !). Le <i>Télétel3</i> est accessible à tous les utilisateurs pendant 60 secondes, l'utilisateur <i>user2</i> y a droit pendant 120 secondes. Les connexions provenant de &quot;linuxbox&quot; ne sont autorisées qu'à &quot;user1&quot;. Tous les utilisateurs de &quot;pcwin&quot; ont droit au service.</p>
<p>La dernière ligne définit une possibilité de numéro de téléphone <i>direct</i> (mot-clé <i>Direct</i>), l'utilisateur saisira directement le numéro lors de la composition dans <i>xtel</i>.</p>
<p>On utilise également le fichier <b>&quot;/usr/X11R6/lib/X11/xtel/xtel.lignes&quot;</b> qui définit les lignes disponibles et la procédure de composition. Ce fichier est de la forme :</p>
<p><i>[Nom du device,]</i> <i>Nom de la ligne[:rtscts]</i> , <i>[Vitesse en bauds,]</i> <i>[Nombre de bits,]</i> <i>[Parité,]</i> <i>chat-script avec le modem</i> , <i>delai maxi de réponse du modem en secondes</i> <i>[,temporisation entre commandes en millisecondes.]</i></p>
<p>Et ce pour chaque ligne utilisable. Si le premier champs (nom du device) est répété sur plusieurs lignes, cela signifie que plusieurs modem physiques sont associés au device logique. Le serveur utilisera alors automatiquement le premier modem disponible.</p>
<p>Si la ligne commence par le caractère &quot;/&quot;, on considère que l'<b>ancienne</b> syntaxe est utilisée. On peut ajouter au nom de la ligne la chaine <i>:rtscts</i> qui précise que cette ligne doit être configurée en controle de flux hardware <i>RTS/CTS</i>. Cette configuration est généralement utile si la vitesse de ligne est supérieure ou égale a 9600 (cas du TVR par exemple). On <b>doit</b> alors configurer le modem (dans le chat-script) afin qu'il gère correctement le RTS/CTS (en général par la commande <i>AT&amp;K3</i> sur un modem compatible <i>HAYES</i>).</p>
<p>Les valeurs de vitesse possibles sont : <b> 50, 75 110, 134, 150, 200, 300, 600, 1200, 1800, 2400, 4800, 9600,</b> <b>19200, 38400</b>, les valeurs de tailles de caractères sont : <b>5, 6, 7, 8</b>, les valeurs de parité sont : <b>E, O, N</b>.</p>
<p>Un &quot;chat-script&quot; est une suite de paires chaine_emise/chaine_attendu entre un processus et un modem (voir UUCP).</p>
<p>Si le chat-script est remplace par la chaine <i>minitel2</i>, la ligne est definie comme utilisant un <b>Minitel 2</b> comme modem.</p>
<p>Si le chat-script est remplace par la chaine <i>minitel1</i>, la ligne est définie comme utilisant un <b>Minitel 1/1B</b> comme modem. A ce moment la, le menu &quot;Services&quot; ne sera pas affiché dans xtel et l'utilisateur devra composer son numéro à la main (le M1/M1B ne sachant théoriquement pas composer de numéro).</p>
<p>Le champ temporisation est optionnel et peut contenir une durée (en ms) d'attente entre l'envoi de chaque commande au modem dans la phase d'initialisation. Il permet un meilleur support de certains anciens modems qui n'acceptaient pas de recevoir un flot de commande trop rapide. S'il n'est pas précisé, aucune temporisation n'est effectuée (c'est le comportement standard de <i>xteld</i>).</p>
<p><b>Exemples :</b> <br/>
</p>
<pre>/dev/cua0,\dat\r OK atdt\T\r CONNECT,30
v23,/dev/cua1,1200,7,E,\dat\r OK atdt\T\r CONNECT,30,250
tvr,/dev/cua2:rtscts,9600,8,N,\dat\r OK atdt\T\r CONNECT,30</pre><p>Ce fichier définit la ligne <i>/dev/cua0</i> sur laquelle on déroule le chat-script suivant :</p>

<pre>	\d			  On attend 1 s pour laisser le modem souffler...  
	at\r OK		  On emet at + CR et on attend OK
	at\T\r CONNECT	  On emet at + le numero + CR et on attend
				  CONNECT</pre><p>Le délai de reponse du modem est de <i>30</i> secondes maxi. Si le délai est dépassé, <i>xteld</i> essayera sur la ligne suivante du fichier jusqu'à un succès ou la fin du fichier.</p>
<p>La ligne <i>v23</i> déclare aussi une temporisation de <i>250ms</i> entre chaque commande transmise au modem.</p>
<p><b>Remarques :</b></p>
<p>Le format du chat-script accepte les séquences suivantes :</p>

<pre>\a		BELL
\n		envoie LF
\r		envoie CR
\t		envoie VT
\d		tempo de 1 s
\T		envoie le numéro de téléphone
\abc		envoie le caractère codé en DECIMAL par abc (3 digits obligatoires)
\xab		envoie le caractère codé en HEXADECIMAL par ab (2 digits)</pre>
<p>Pour certains modems, il faudra <b>OBLIGATOIREMENT</b> préciser une tempo \d avant la premier commande <i>at</i>.</p>
<p>Dans le cas d'un fonctionnement en réseau, <i>xteld</i> utilise à priori le port TCP numéro 1313 défini dans le fichier &quot;/etc/services&quot;</p> <h2>VOIR AUSSI</h2>
<p>xtel inetd</p> <h2>FICHIERS</h2><pre>/usr/X11R6/lib/X11/xtel/xtel.lignes
/usr/X11R6/lib/X11/xtel/xtel.services
/usr/X11R6/lib/X11/xtel/xtel.log
/etc/services
/etc/inetd.conf</pre><h2>COPYRIGHT</h2>
<p>Copyright 1991-98, LECTRA-SYSTEMES et Pierre Ficheux</p> <h2>AUTEUR</h2>
<p>Pierre FICHEUX	 LECTRA-SYSTEMES ZI Marticot 33610 Cestas FRANCE</p>
