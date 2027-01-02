---
title: "pioneers-editor(6)"
name: "pioneers-editor"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pioneers-editor/"
description: "pioneers-editor – Editor for the Pioneers boardgame"
---

<p>pioneers-editor – Editor for the Pioneers boardgame</p>
 <h2>SYNOPSIS</h2>
<pre><code>pioneers-editor [filename]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pioneers-editor</b> command.</p>
<p>Pioneers is an implementation of the popular, award-winning &quot;Settlers of Catan&quot; board game for the GNOME desktop environment. It uses a client/server model for networked play of between two and eight players. You will need to connect to a machine running either <b>pioneers-server-gtk</b> or <b>pioneers-server-console</b> to play. An AI client, <b>pioneersai</b>, is also available.</p>
<p><b>Pioneers-editor</b> can be used to create new board layouts. Clicking on the plus and minus signs on the side of the board will increase and decrease the board size respectively. Left clicking on a tile allows one to select the terrain type; Middle or right clicking allows one to set the chit number or port type and orientation. The chit number can also be set by pressing the number key(s) while the pointer is hovering over the tile.</p>
<p>In the settings tab, several game settings can be adjusted.</p>
 <h2>PLAYING</h2>
<p>Games created with pioneers-editor can be played with pioneers-server-gtk and pioneers-server-console, if they are installed in the global game directory. Alternatively, they can be played with pioneers-server-console, by using the <i>--file</i> option.</p>
 <h2>OPTIONS</h2>
<p>Pioneers-editor accepts the standard GTK+/GNOME commandline options. See <i>pioneers-editor --help</i> for details.</p>
 <h2>FILES</h2>
<p><b>/usr/share/games/pioneers/*.game</b></p>
<p>Global game files. Games which are installed here can be selected by title, and played from pioneers-server-gtk.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Bas Wijnen &lt;shevek@fmf.nl&gt;. Pioneers was written by Dave Cole &lt;dave@dccs.com.au&gt;, Andy Heroff &lt;aheroff@mediaone.net&gt;, and Roman Hodek &lt;roman@hodek.net&gt;, with contributions from many other developers on the Internet; see the AUTHORS file in the pioneers distribution for a complete list of contributing authors.</p>
 <h2>SEE ALSO</h2>
<p><b>pioneers(6)</b>, <b>pioneers-server-gtk(6)</b>, <b>pioneers-server-console(6)</b>, <b>pioneersai(6)</b></p>
