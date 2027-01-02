---
title: "biloba(6)"
name: "biloba"
section: "6"
letter: "b"
url: "/docs/linux/man/6-biloba/"
description: "biloba – multiplayer strategy board game"
---

<p>biloba – multiplayer strategy board game</p> <h2>SYNOPSIS</h2>
<pre><code>biloba [server]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>biloba</b> command.</p>
<p>This manual page was written for the Debian™ distribution because the original program does not have a manual page.</p>
<p><b>biloba</b> is an abstract strategy board game which allows up to four players.</p>
<p>Allows single player gaming against its own AI engine, and multiplayer gaming through the network.</p> <h2>GAME RULES</h2>
<p>Game has a help facility included, the question mark icon on the top right corner. After clicking it rules are fully explained with graphic diagrams. Just click on the anywhere screen to advance help screens.</p>
<p>For completeness a summary of the rules extracted from the game homepage is included below.</p> <h3>Goal</h3>
<p>The goal of the game is to remove all opponent's pawns from the board.</p> <h3>Moving</h3>
<p>A pawn can move to next free tile in any direction (a). A pawn can also jump over any other pawn, one at a time, but never backwards (b).</p>

<pre>  · | · | ·       · |   | · |   | ·
 ---+---+---     ---+---+---+---+---
  · | O | ·         | X | X | X |
 ---+---+---     ---+---+---+---+---
  · | · | ·       · | X | O | X | ·
 (a) Movement    (b) Jumping
</pre> <h3>Taking and replacing</h3>
<p>An enemy pawn is taking by placing two pawns on each side of one of its horizontal, vertical or diagonal axis.</p>

<pre>    |   |         | X |         |   | X
 ---+---+---   ---+---+---   ---+---+---
  X | O | X       | O |         | O |
 ---+---+---   ---+---+---   ---+---+---
    |   |         | X |       X |   |
</pre>
<p>The pawn is then removed from the board, and replaced by one of the two pawns that took it out.</p>

<pre>    |   |         | X |         |   | 🡗
 ---+---+---   ---+---+---   ---+---+---
  X | X | ←       | X |         | X |
 ---+---+---   ---+---+---   ---+---+---
    |   |         | ↑ |       X |   |
</pre>
<p>If more than one enemy pawns are taken in a same move, they will be all taken out of the board before doing the replacement.</p>

<pre>    | X | X       | X | X       | X | 🡗
 ---+---+---   ---+---+---   ---+---+---
  X | O |       X |   |       X | X |
 ---+---+---   ---+---+---   ---+---+---
    | O | X     X |   | X     X | X | ←
</pre>
<p>If replacing a pawn lets you take out other ones, they must be removed first, and followed by more replacements.</p>
<p>Taking pawns is mandatory when possible, and unlimited.</p>
<p>If a player is forced to take pawns at the beginning of the turn then take movements are made, replacements are made and turn is over.</p>
<p>If a player can take a pawn while not in turn (in 3 or 4 players games), will wait for the turn, and make take if it is still possible.</p>
<p>The turn is over when the player which started it has done all the possible takes and replacements.</p> <h3>Special tile</h3>
<p>The tile at the center of the board is special. When a pawn enters it it's required to move again to any of the seven adjacent tiles.</p>
<p>Pawns can't stop on the special tile.</p>
<p>The special tile is not accessible by jumping over a pawn.</p> <h3>End of game</h3>
<p>The winner is the last player to have at least three pawns on the board.</p>
<p>As soon as a player only has two pawns left, and can't take an opponent's pawn out just after, that player loses and the two pawns left are removed from the board.</p>
<p>If, after having lost a pawn, player can take another pawn by doing a move, it's a draw.</p> <h2>OPTIONS</h2>
<p>The optional machine name or address where a peer <b>biloba</b> is listening for a network game. Port used is <i>8000</i>.</p> <h2>SEE ALSO</h2>
<p><b>biloba-server</b>(6), Game homepage &lt;http://biloba.sourceforge.net/&gt;.</p> <h2>AUTHORS</h2>
<p><b>biloba</b> was created and coded by Guillaume Demougeot &lt;mailto:dmgt@wanadoo.fr&gt; and Colin Leroy &lt;mailto:colin@colino.net&gt;.</p>
<p>This manual page was written by Ricardo Mones &lt;mailto:mones@debian.org&gt; for the Debian™ system (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2019 Ricardo Mones</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
