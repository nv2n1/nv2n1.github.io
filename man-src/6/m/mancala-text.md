---
title: "mancala-text(6)"
name: "mancala-text"
section: "6"
letter: "m"
url: "/docs/linux/man/6-mancala-text/"
description: "mancala – simple board game for human player and computer"
---

<p>mancala – simple board game for human player and computer</p> <h2>SYNOPSIS</h2>
<pre><code>mancala level-top level-bottom number-of-stones
xmancala [-stones N]
mancala-text</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mancala</b> and <b>xmancala</b> commands. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>mancala</b> runs the game in the console, while <b>xmancala</b> is a fancy X-interface. <b>mancala-text</b> is a shell script to run mancala in a console from the Debian menu system.</p>
<p>When run as <b>xmancala</b> the program has no options, and should be self-explanatory. Built in buttons and sliders control the difficulty level (default 4), and bring up the rules of the game.</p>
<p>The console version, <b>mancala</b>, has no access to the rules, and the difficulty level can only be set on the command line (see below). When it is your turn to play, you enter the letter of the cell that you want to move the stones from, <i>A</i> to <i>F</i> (case insensitive). The rules are contained in the file <i>/usr/share/doc/mancala/RULES</i>.</p> <h2>OPTIONS</h2>
<p>When run as <b>mancala</b>, the program normally takes two arguments, <i>level-top</i> and <i>level-bottom</i>, one of which should be <i>0</i> to represent the human player (you), and the other should be in the range <i>1</i> to <i>9</i>, to represent the skill level of the computer player. The first argument represents the top player, who starts.</p>
<p>Alternatively, you can give a single argument or two non-zero arguments, to watch the computer playing itself, or two zero arguments, to play against another human player on the same console.</p>
<p>For the console version, you can add a third argument to specify the number of stones per hole. For xmancala you can specify the number of stones per hole using the -stones N argument.</p>
<p>On Debian systems, the shell script <b>mancala-text</b> is provided to facilitate running mancala in a console, from the Debian menu system. This script will run mancala with a difficulty level of 4, and will pause when the game is finished, to enable the player to view the final screen.</p> <h2>SEE ALSO</h2>
<p>&lt;http//en.wikipedia.org/wiki/Mancala&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was written by Andrew Gray &lt;ajpg@debian.org&gt; for the Debian GNU/Linux system (but may be used by others). The program was written by Sverre H. Huseby and Glenn T. Lines.</p>
