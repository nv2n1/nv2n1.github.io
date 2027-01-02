---
title: "bearoffdump(6)"
name: "bearoffdump"
section: "6"
letter: "b"
url: "/docs/linux/man/6-bearoffdump/"
description: "bearoffdump – dump a position from the GNU Backgammon bearoff database"
---

<p>bearoffdump – dump a position from the GNU Backgammon bearoff database</p> <h2>SYNOPSIS</h2>
<pre><code>bearoffdump file id</code></pre><h2>DESCRIPTION</h2>
<p><b>bearoffdump</b> takes the path to a GNU Backgammon bearoff database and a position number and dumps the bearoff information for that position. It can be called on either the one-sided bearoff database, normally <i>/usr/share/gnubg/gnubg_os0.bd</i>; or the two-sided bearoff database, normally <i>/usr/share/gnubg/gnubg_ts0.bd</i>. The output from the former includes the probabilities of bearing off all checkers in varying numbers of moves. The latter only gives the probability of winning and doubling cube equity.</p>
<p>The <i>id</i> is difficult to derive if you don't know GNU Backgammon internals. Each possible combinatorial position of checkers and points is assigned a position number, <i>id</i> divided by that number is the player position, and <i>id</i> modulo that number is the opponent position. The number of points and checkers is set when building the bearoff database and are shown by <b>bearoffdump</b> when run with any <i>id</i>.</p> <h2>SEE ALSO</h2>
<p><i>gnubg</i>(6)</p> <h2>AUTHORS</h2>
<p>Joseph Heled, Øystein Johansen, Jørn Thyssen, and Gary Wong, with the assistance of many others &lt;bug-gnubg@gnu.org&gt;.</p>
<p>This manual page was written by Russ Allbery &lt;rra@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It may be redistributed and/or modified under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation (the same license as GNU Backgammon).</p>
